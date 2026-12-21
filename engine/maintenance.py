"""Guarded maintenance on disposable hosts. Upgrades target only a fresh kind node."""
import json
import shutil
from pathlib import Path
import subprocess
import recovery as rec
from exam import HOME,call,k,get
from native_control import RESCUE,preflight,digest,healthy
from workloads import until,require
from evidence import answer

CFG=Path('/var/lib/kubelet/config.yaml')
TARGET='v1.37.1'
BIN={'kubeadm':'087b6340dcea496f2cde2b3888ecd414354c08a0aceabd6b7ca195cccb66ecd3',
     'kubelet':'cee008c1640c3b41820ef31d35b3cffc132b0c4b78c288be2b8022ebc7aa8293',
     'kubectl':'65691ff77eb6fa44c908b77a1082c9f092c3b9733b5cefabec0d1104890e21a8'}


PROBES=('readinessProbe','livenessProbe','startupProbe')


def probe_ports(container):
    names={entry.get('name'):entry['containerPort'] for entry in container.get('ports',[])}
    ports=[container[probe]['httpGet']['port'] for probe in PROBES]
    return [names.get(port,port) for port in ports]


def break_probes(raw,container):
    require('--secure-port=6443' in raw and probe_ports(container)==[6443]*3,
            'Expected three API probes on the secure listener')
    changed=raw
    for port in {container[probe]['httpGet']['port'] for probe in PROBES}:
        changed=changed.replace(' port: '+str(port)+'\n',' port: 6433\n')
    require(changed.count(' port: 6433\n')==3,'Unexpected probe ports')
    return changed


def setup(q,s):
    if q=='A35':
        import nodes
        nodes.init(q,s)
        require(nodes.cp('kubeadm','version','-o','short')=='v1.37.0','Unexpected start version')
        s['node']=get('node/'+nodes.CP)['metadata']['uid']
        s['worker']=get('node/'+nodes.W)['metadata']['uid']
        for name,sha in BIN.items():
            path=nodes.D/(name+'.next')
            call('curl','-fsSL','--retry','3','https://dl.k8s.io/release/'+TARGET+'/bin/linux/amd64/'+name,'-o',str(path),seconds=180)
            require(digest(path)==sha,'Unexpected binary '+name)
            call('docker','cp',str(path),nodes.CP+':/root/'+name+'.next')
            nodes.cp('test','-s','/root/'+name+'.next')
        return
    preflight(s)
    f=CFG if q=='T34' else rec.API
    require(f.is_file() and not f.is_symlink(),'Missing stock configuration')
    raw=f.read_text()
    if q=='T34':
        rec.dbinit('T23',s)
        old='clientCAFile: /etc/kubernetes/pki/ca.crt'
        require(raw.count(old)==1,'Unexpected kubelet CA')
        changed=raw.replace(old,old+'.missing')
    else:
        mirror=get('pod/kube-apiserver-controlplane','kube-system')
        changed=break_probes(raw,mirror['spec']['containers'][0])
    s['original']=digest(f)
    backup=RESCUE/f.name
    shutil.copy2(f,backup)
    candidate=RESCUE/'staging'
    shutil.copy2(f,candidate)
    candidate.write_text(changed)
    candidate.replace(f)
    try:
        if q=='T34':
            call('systemctl','restart','--no-block','kubelet')
            until(lambda:'ca.crt.missing' in call('journalctl','-u','kubelet','-n','12','--no-pager')
                  and rec.containers('etcd'),'kubelet CA failure',90)
        else:
            until(lambda:'6433' in call('journalctl','-u','kubelet','-n','90','--no-pager')
                  or any(v.get('containerID') and not v.get('ready') for v in
                         get('pod/kube-apiserver-controlplane','kube-system')['status']['containerStatuses']),
                  'unhealthy mirror Pod',150)
    except BaseException:
        shutil.copy2(backup,candidate)
        candidate.replace(f)
        if q=='T34':call('systemctl','restart','--no-block','kubelet')
        raise


def check(q,s):
    if q=='A35':
        import nodes
        nodes.active()
        n=get('node/'+nodes.CP)
        worker=get('node/'+nodes.W)
        v=json.loads(k('version','-o','json'))
        return (nodes.health() and n['metadata']['uid']==s['node'] and not n['spec'].get('unschedulable')
            and any(c['type']=='Ready' and c['status']=='True' for c in n['status']['conditions'])
            and worker['metadata']['uid']==s['worker'] and not worker['spec'].get('unschedulable')
            and worker['status']['nodeInfo']['kubeletVersion']=='v1.37.0'
            and any(c['type']=='Ready' and c['status']=='True' for c in worker['status']['conditions'])
            and v['serverVersion']['gitVersion']==n['status']['nodeInfo']['kubeletVersion']==TARGET
            and nodes.cp('kubeadm','version','-o','short')==TARGET
            and json.loads(nodes.cp('kubectl','version','--client','-o','json'))['clientVersion']['gitVersion']==TARGET
            and 'kubernetesVersion: '+TARGET in get('cm/kubeadm-config','kube-system')['data']['ClusterConfiguration']
            and all(get('pod/kube-'+c+'-'+nodes.CP,'kube-system')['spec']['containers'][0]['image'].endswith(':'+TARGET)
                    for c in ['apiserver','scheduler','controller-manager']))
    if not rec.health(s):return False
    if q=='T35':
        mirror=get('pod/kube-apiserver-controlplane','kube-system')
        c=mirror['spec']['containers'][0]
        return (digest(rec.API)==s['original'] and mirror['status']['containerStatuses'][0]['ready']
                and probe_ports(c)==[6443]*3)
    return (digest(CFG)==s['original'] and call('systemctl','is-active','kubelet')=='active'
            and any(c['type']=='Ready' and c['status']=='True' for c in get('node/controlplane')['status']['conditions'])
            and 'snapshot' in answer('save.log').lower() and 'direct.db' in answer('save.log')
            and 'restore' in answer('restore.log').lower() and 'trial' in answer('restore.log')
            and rec.database('T23',s))

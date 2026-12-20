"""Native two-node recovery drills. Fail closed outside the dedicated Killercoda image."""
import os, json, shutil, time, subprocess, hashlib
from pathlib import Path
from native_control import preflight,playground,healthy,containers,MAN,RESCUE,CA,digest
from exam import k,get,call,HOME,save
from workloads import create,resource,require,until,patch,deploy,pod,container,ready,rolled
API=MAN/'kube-apiserver.yaml'
BACK=Path('/var/backups/cka')
DB=Path('/var/lib/etcd/member/snap/db')
PKI=Path('/etc/kubernetes/pki/etcd')
CLIENT=['etcdctl','--endpoints=https://127.0.0.1:2379','--cacert='+str(PKI/'ca.crt'),'--cert='+str(PKI/'healthcheck-client.crt'),'--key='+str(PKI/'healthcheck-client.key')]
PROOF='cka-proof'
API_IDS='T1 T2 T3 m1 X2a X2b L8a L9a L9b'.split()
WORKERS='T8 X1b T15 T28 L7a L7b L11b m12'.split()
RESTORES='T5 T6 T7 T12 T21 T22 T26'.split()
SNAPS='T4 T23 m2'.split()
DATABASE=RESTORES+SNAPS+['T19','T20','T27']
IDS=API_IDS+WORKERS+DATABASE+'T9 T13 T14 T16 T17 T18 T24 L8b X1a'.split()
def ssh(*args):
    return call('ssh','-o','BatchMode=yes','-o','ConnectTimeout=5','node01',*args)
def lease():
    return get('lease/node01','kube-node-lease')['spec']['renewTime']
def up():
    return any(c['type']=='Ready' and c['status']=='True' for c in get('node/node01')['status']['conditions'])
def health(s):
    if not playground() or digest(CA)!=s['ca'] or not healthy():return False
    return (get('ns/kube-system')['metadata']['uid']==s['cluster'] and get('ns/'+PROOF)['metadata']['uid']==s['proof'] and get('cm/original',PROOF)['metadata']['uid']==s['marker'])
def static(q,s):
    svc='kube-apiserver' if q in API_IDS else 'kube-controller-manager' if q=='T9' else 'kube-scheduler'
    f=MAN/(svc+'.yaml')
    require(f.is_file() and not f.is_symlink() and containers(svc),'Original static Pod unavailable')
    hold=RESCUE/f.name
    s['component']=svc
    if q in ('T3','L8a','L8b','T9'):f.rename(hold)
    else:
        original=f.read_text()
        old='--etcd-servers=https://127.0.0.1:2379'
        new=old[:-4]+{'T2':'2378','X2b':'2380'}.get(q,'2399')
        if q=='L9b':new=old.replace('127.0.0.1','127.0.0.2')
        if q=='L9a':
            old='--etcd-cafile=/etc/kubernetes/pki/etcd/ca.crt'
            new='--etcd-cafile=/etc/kubernetes/pki/ca.crt'
        if q=='X2a':new='--etcd-servers-typo=https://127.0.0.1:2379'
        require(original.count(old)==1,'Unrecognized API manifest')
        shutil.copy2(f,hold)
        tmp=RESCUE/'staged'
        shutil.copy2(f,tmp)
        tmp.write_text(original.replace(old,new))
        tmp.replace(f)
    try:
        if q in API_IDS:
            until(lambda:subprocess.run(['kubectl','--request-timeout=4s','get','--raw=/readyz'],capture_output=True,timeout=10).returncode!=0,'API readiness failure',150)
            require(hold.exists() and containers('etcd'),'Missing recovery copy or stopped etcd')
            return
        until(lambda:not containers(svc),'expected stopped '+svc,150)
        if q=='T9':
            create(deploy('lost',[container()],PROOF,3))
            time.sleep(3)
            require(not get('rs',PROOF)['items'],'ReplicaSet already exists')
        else:
            create(pod('waiting',PROOF))
            time.sleep(4)
            require(not get('pod/waiting',PROOF)['spec'].get('nodeName'),'Pod already assigned')
    except BaseException:
        if hold.exists():hold.replace(f)
        raise
def worker(q,s):
    require(ssh('hostname','-s')=='node01' and ssh('systemctl','is-active','kubelet')=='active','Expected the stock node01 worker')
    s['worker']=get('node/node01')['metadata']['uid']
    if q=='X1a':
        k('cordon','node01')
    else:
        unit='containerd' if q in ('L7b','m12') else 'kubelet'
        s['unit']=unit
        if q in ('T15','L11b'):
            # Move the link only. Never copy keys between nodes or replace a CA.
            ssh('test -L /var/lib/kubelet/pki/kubelet-client-current.pem && test ! -e /root/cka-client-link')
            s['target']=ssh('readlink /var/lib/kubelet/pki/kubelet-client-current.pem')
            ssh('mv /var/lib/kubelet/pki/kubelet-client-current.pem /root/cka-client-link')
        try:
            if q in ('T15','L11b'):ssh('systemctl restart --no-block kubelet')
            else:ssh('systemctl stop '+unit)
            until(lambda:not up(),'worker to stop reporting Ready',140)
        except BaseException:
            if q in ('T15','L11b'):ssh('mv -n /root/cka-client-link /var/lib/kubelet/pki/kubelet-client-current.pem')
            ssh('systemctl restart '+unit)
            raise
    s['lease']=lease()
    create(pod('waiting',PROOF,nodeSelector={'kubernetes.io/hostname':'node01'}))
def records(q):
    return ('checkout','invoice','batch','may','june') if q in ('T21','T22','T26') else ('shop','release','color','blue','green')
def dbinit(q,s):
    require(shutil.which('etcdctl') and shutil.which('etcdutl'),'Expected native etcd tools')
    BACK.mkdir(mode=0o700,exist_ok=True)
    require(not BACK.is_symlink() and not any(BACK.iterdir()),'Expected empty /var/backups/cka')
    ns,name,key,before,after=records(q)
    create(resource('Namespace',ns))
    cm=create(resource('ConfigMap',name,ns,data={key:before}))
    s['uid']=cm['metadata']['uid'];s['rev']=int(cm['metadata']['resourceVersion'])
    s['api']=containers('kube-apiserver');s['member']=containers('etcd')
    if q in SNAPS:return
    if q=='T19':
        save(RESCUE/'client.txt',' '.join(CLIENT).replace('/etcd/ca.crt','/ca.crt')+' endpoint health\n')
        return
    snap=BACK/'before.db'
    call(*CLIENT,'snapshot','save',str(snap),seconds=75)
    s['digest']=digest(snap)
    if q=='T20':
        other=BACK/'second.db'
        shutil.copy2(snap,other)
        with other.open('r+b') as f:
            f.seek(-1,2);last=f.read(1);f.seek(-1,2);f.write(bytes([last[0]^1]))
        save(BACK/'trusted.sha256',s['digest']+'  original.db\n')
        return
    if q=='T27':
        # Use a genuine offline backend, never the active kubeadm data directory.
        staged=RESCUE/'offline'
        call('etcdutl','snapshot','restore',str(snap),'--data-dir',str(staged))
        (staged/'member/snap/db').rename(BACK/'offline.db')
        snap.rename(RESCUE/'setup-snapshot.db')
        save(BACK/'offline.sha256',digest(BACK/'offline.db')+'  offline.db\n')
        return
    if q=='T26':
        k('-n',ns,'delete','cm',name)
        create(resource('ConfigMap',name,ns,data={key:before}))
        save(RESCUE/'invoice.uid',s['uid']+'\n')
    else:patch('cm/'+name,ns,{'data':{key:after}})
    s['later']=int(get('cm/'+name,ns)['metadata']['resourceVersion'])
    if q=='T21':
        peer=next(l.split('--initial-advertise-peer-urls=')[1].strip() for l in (MAN/'etcd.yaml').read_text().splitlines() if '--initial-advertise-peer-urls=' in l)
        require(peer.startswith('https://') and peer.endswith(':2380'),'Unknown peer URL')
        call('etcdutl','snapshot','restore',str(snap),'--name=controlplane','--initial-cluster=controlplane='+peer,'--initial-advertise-peer-urls='+peer,'--bump-revision=1000000000','--mark-compacted','--data-dir=/var/lib/etcd-may')
def restored_mount(s):
    # A restored snapshot can reintroduce a stale etcd mirror Pod into the API.
    # Inspect the running container on the original host, never the mirror.
    ids=containers('etcd').split()
    if len(ids)!=1 or ids[0]==s['member']:return False
    status=json.loads(call('crictl','inspect',ids[0]))['status']
    paths=[m.get('hostPath') for m in status['mounts'] if m.get('containerPath')=='/var/lib/etcd']
    if len(paths)!=1 or not paths[0] or not Path(paths[0]).is_absolute():return False
    return status['state']=='CONTAINER_RUNNING' and Path(paths[0]).resolve()!=Path('/var/lib/etcd').resolve()

def database(q,s):
    ns,name,key,before,after=records(q)
    if q in SNAPS:
        f=BACK/('direct.db' if q=='T23' else 'before.db')
        if digest(f)!=Path(str(f)+'.sha256').read_text().split()[0] or s['api']!=containers('kube-apiserver') or s['member']!=containers('etcd'):return False
        content=f.read_bytes()
        if len(content)%512!=32 or s['uid'].encode() not in content or hashlib.sha256(content[:-32]).digest()!=content[-32:]:return False
        rev=json.loads(call('etcdutl','snapshot','status',str(f),'-w','json'))['revision']
        if rev<s['rev']:return False
        if q=='T23':
            d=next(BACK/x for x in ['test','trial'] if (BACK/x/'member/wal').is_dir())
            data=d/'member/snap/db'
            return s['uid'].encode() in data.read_bytes() and json.loads(call('etcdutl','snapshot','status',str(data),'-w','json'))['revision']==rev
        return True
    if q=='T19':
        return 'is healthy' in (HOME/'health.txt').read_text() and s['member']==containers('etcd') and subprocess.run(CLIENT+['endpoint','health'],capture_output=True,timeout=9).returncode==0
    if q=='T20':return digest(BACK/'selected.db')==s['digest']
    if q=='T27':
        trial=BACK/'trial/member/snap/db'
        return (BACK/'trial/member/wal').is_dir() and s['uid'].encode() in trial.read_bytes() and s['member']==containers('etcd')
    cm=get('cm/'+name,ns)
    if cm['metadata']['uid']!=s['uid'] or cm['data'][key]!=before or not DB.is_file():return False
    if not restored_mount(s):return False
    msg=subprocess.run(CLIENT+['get','/registry/configmaps/'+ns+'/'+name,'--keys-only','--rev='+str(s['later'])],capture_output=True,text=True,timeout=12)
    if 'has been compacted' not in msg.stderr+msg.stdout:return False
    if q in ('T7','T12','T22'):
        proof=get('cm/post-check',ns)
        return proof['data']['ok']=='yes' and int(proof['metadata']['resourceVersion'])>s['later']
    return True
def setup(q,s):
    preflight(s)
    if q in API_IDS+['T9','L8b']:return static(q,s)
    if q in WORKERS+['X1a']:return worker(q,s)
    if q in DATABASE:return dbinit(q,s)
    if q in ('T13','T14'):
        import secondary
        return secondary.setup(q,s)
    if q=='T17':
        f=HOME/'lab.conf'
        require(not f.exists() and not f.is_symlink(),'Existing lab.conf')
        shutil.copyfile('/etc/kubernetes/admin.conf',f);f.chmod(0o600)
        cfg=json.loads(k('--kubeconfig='+str(f),'config','view','--raw','-o','json'))
        s['config']=hashlib.sha256(json.dumps(cfg,sort_keys=True).encode()).hexdigest()
        k('--kubeconfig='+str(f),'config','set-cluster',cfg['clusters'][0]['name'],'--server=https://127.0.0.1:18449')
    elif q=='T18':
        k('-n',PROOF,'create','sa','operator')
        k('-n',PROOF,'create','role','read','--verb=get','--resource=pods')
        k('-n',PROOF,'create','rolebinding','read','--role=read','--serviceaccount='+PROOF+':operator')
    elif q in ('T16','T24'):
        c=container('web','mkdir -p /www; echo ready >/www/index.html; httpd -f -p 8080 -h /www',readinessProbe={'httpGet':{'path':'/bad' if q=='T16' else '/','port':8080},'periodSeconds':2})
        create(deploy('web',[c],PROOF,2))
        if q=='T16':
            until(lambda:'Running' in [o['status']['phase'] for o in get('pods',PROOF)['items']],'running web containers')
        else:
            from workloads import service
            create(service('web',PROOF))
            create(pod('probe',PROOF))
            until(lambda:rolled('web',PROOF,2) and ready('probe',PROOF),'recovered workload')
    else:raise RuntimeError('Missing recovery recipe')
def check(q,s):
    if not health(s):return False
    if q in DATABASE:return database(q,s)
    if q in API_IDS:return bool(containers('kube-apiserver'))
    if q=='T9':return bool(containers(s['component'])) and rolled('lost',PROOF,3)
    if q=='L8b':return bool(containers('kube-scheduler')) and ready('waiting',PROOF)
    if q in WORKERS+['X1a']:
        if q in ('T15','L11b') and ssh('readlink /var/lib/kubelet/pki/kubelet-client-current.pem')!=s['target']:return False
        return (get('node/node01')['metadata']['uid']==s['worker'] and up() and lease()>s['lease'] and ready('waiting',PROOF) and get('pod/waiting',PROOF)['spec']['nodeName']=='node01' and not get('node/node01')['spec'].get('unschedulable'))
    if q in ('T13','T14'):
        import secondary
        return secondary.check(q,s)
    if q=='T17':
        f='--kubeconfig='+str(HOME/'lab.conf')
        cfg=json.loads(k(f,'config','view','--raw','-o','json'))
        return hashlib.sha256(json.dumps(cfg,sort_keys=True).encode()).hexdigest()==s['config'] and k(f,'get','--raw=/readyz')=='ok'
    if q=='T18':
        rule=get('role/read',PROOF)['rules']
        return (len(rule)==1 and rule[0]['apiGroups']==[''] and rule[0]['resources']==['pods'] and set(rule[0]['verbs'])=={'get','list'} and k('-n',PROOF,'auth','can-i','list','pods','--as=system:serviceaccount:cka-proof:operator')=='yes')
    if q=='T16':
        c=get('deploy/web',PROOF)['spec']['template']['spec']['containers'][0]
        return rolled('web',PROOF,2) and c['readinessProbe']['httpGet']==dict(path='/',port=8080,scheme='HTTP')
    if q=='T24':
        from workloads import request
        return (HOME/'proof.txt').read_text().split()==['before','ready'] and up() and rolled('web',PROOF,2) and request(PROOF,'probe','http://web/')=='ready'
    return False

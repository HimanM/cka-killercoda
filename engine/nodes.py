"""Node changes are restricted to the containers just created by kind."""
import os,json,time,subprocess,ipaddress
from pathlib import Path
from workloads import *
from practice import HERE
D=HOME/'fault'
CP='exam-control-plane'
W='exam-worker'
API='/etc/kubernetes/manifests/kube-apiserver.yaml'
ETCD='/etc/kubernetes/manifests/etcd.yaml'
def docker(node,*args,data=None):
    require(node in (CP,W) and call('docker','inspect','-f','{{.Id}}',node)==(D/(node+'.id')).read_text().strip(),'Nested container changed')
    return call('docker','exec','-i',node,*args,data=data if data is not None else '',seconds=55)
def cp(*a):return docker(CP,*a)
def worker(*a):return docker(W,*a)
def active():
    os.environ['KUBECONFIG']=str(D/'config')
    os.environ['PATH']=str(D/'bin')+':'+os.environ['PATH']
    require(k('config','current-context')=='kind-exam','Wrong context')
def health():
    return k('get','--raw=/readyz')=='ok' and get('ns/kube-system')['metadata']['uid']==(D/'uid').read_text()
def waiting():
    create(pod('waiting','drill',nodeSelector={'kubernetes.io/hostname':W}))
def nodeIP(node):
    return next(x['address'] for x in get('node/'+node)['status']['addresses'] if x['type']=='InternalIP')
def lease():
    return get('lease/'+W,'kube-node-lease')['spec']['renewTime']
def conf(node):
    return '/etc/cni/net.d/10-flannel.conflist'
def etcd_tools():
    filename='etcd-v3.6.7-linux-amd64'
    archive=str(D/'etcd.tgz')
    call('curl','-fsSL','--retry','2','https://github.com/etcd-io/etcd/releases/download/v3.6.7/'+filename+'.tar.gz','-o',archive,seconds=150)
    call('sha256sum','-c','-',data='cf8af880c5a01ee5363cefa14a3e0cb7e5308dcf4ed17a6973099c9a7aee5a9a  '+archive+'\n')
    call('tar','-xzf',archive,'-C',str(D),*[filename+'/'+x for x in ('etcdctl','etcdutl')])
    cp('mkdir','-p','/var/backups/cka')
    for name in ('etcdctl','etcdutl'):
        call('docker','cp',str(D/filename/name),CP+':/usr/local/bin/'+name)
    cp('etcdctl','version')
def snap(q):
    return '/var/backups/cka/'+('direct' if q=='T23' else 'before')+'.db'
def init(q,s):
    if subprocess.run(['bash',str(HERE/'fault/setup.sh'),q],timeout=950).returncode:
        raise RuntimeError('Nested cluster setup failed. See the preceding output.')
    active();require(health(),'Missing baseline API')
    if q=='A35':return
    if q in ('B1','L24a'):
        require(not get('ds/kube-flannel-ds','kube-flannel',True),'CNI already exists')
    elif q in ('B2','L30b'):
        k('-n','kube-flannel','delete','ds','kube-flannel-ds','--wait=false')
        until(lambda:not get('ds/kube-flannel-ds','kube-flannel',True),'removed DaemonSet')
    elif q in ('B3','L5b'):
        s['dns']=get('svc/kube-dns','kube-system')['metadata']['uid']
        patch('svc/kube-dns','kube-system',{'spec':{'selector':{'k8s-app':'missing'}}})
        until(lambda:not any(x.get('endpoints') for x in json.loads(k('-n','kube-system','get','endpointslice','-l','kubernetes.io/service-name=kube-dns','-o','json'))['items']),'empty DNS endpoints')
    elif q in ('L32a','J11'):
        core=get('cm/coredns','kube-system')['data']['Corefile']
        save(D/'Corefile',core)
        lines=['    forward . 127.0.0.1' if l.strip().startswith('forward .') and '{' not in l else l.replace('forward . /etc/resolv.conf','forward . 127.0.0.1') for l in core.splitlines()]
        require('forward . 127.0.0.1' in '\n'.join(lines) and 'loop' in core,'Unexpected Corefile')
        patch('cm/coredns','kube-system',dict(data=dict(Corefile='\n'.join(lines)+'\n')))
        k('-n','kube-system','rollout','restart','deployment/coredns')
        until(lambda:any('loop' in k('-n','kube-system','logs',p['metadata']['name'],'--previous').lower() for p in json.loads(k('-n','kube-system','get','pods','-l','k8s-app=kube-dns','-o','json'))['items'] if p.get('status',{}).get('containerStatuses',[{}])[0].get('restartCount',0)),'DNS loop')
    elif q in ('T1','T2','T3','m1','B4','L8a','L9a','L9b'):
        cp('cp',API,'/root/api.original')
        if q in ('L8a','T3'):cp('mv',API,'/root/api.displaced')
        elif q=='L9a':cp('sed','-i','s@--etcd-cafile=/etc/kubernetes/pki/etcd/ca.crt@--etcd-cafile=/etc/kubernetes/pki/ca.crt@',API)
        else:
            endpoint={'T2':'127.0.0.1:2378','L9b':'127.0.0.2:2379'}.get(q,'127.0.0.1:2399')
            cp('sed','-i','s@127.0.0.1:2379@'+endpoint+'@',API)
        require(cp('cat',ETCD),'Missing etcd')
        until(lambda:not cp('crictl','ps','--name','kube-apiserver','-q'),'stopped API',120)
        require(subprocess.run(['kubectl','--request-timeout=3s','get','--raw=/readyz'],capture_output=True).returncode!=0,'API still ready')
    elif q in ('L8b','B6'):
        cp('mv','/etc/kubernetes/manifests/kube-scheduler.yaml','/root/kube-scheduler.yaml')
        until(lambda:not cp('crictl','ps','--name','kube-scheduler','-q'),'stopped scheduler')
        create(pod('waiting','drill'))
        time.sleep(4)
        require(not get('pod/waiting','drill')['spec'].get('nodeName'),'Unexpected scheduling')
    elif q in ('B5','L28a','J7'):
        if q=='B5':selector={'drill.invalid/pool':'retired'}
        else:
            selector={'kubernetes.io/hostname':CP}
            require(get('pod/probe','drill')['spec']['nodeName']==W,'Probe must run on worker')
        patch('ds/kube-proxy','kube-system',{'spec':{'template':{'spec':{'nodeSelector':selector}}}})
        until(lambda:get('ds/kube-proxy','kube-system')['status']['desiredNumberScheduled']==(0 if q=='B5' else 1) and not docker(CP if q=='B5' else W,'crictl','ps','--name','kube-proxy','-q'),'proxy absent')
        create(pod('site','drill',[server()]))
        create(service('site','drill'))
        until(lambda:ready('site','drill'),'healthy backend')
        require(not request('drill','probe','http://site/'),'Unexpected proxy response')
    elif q in ('L7a','L7b','m12','T8','L11b'):
        if q=='L11b':
            worker('cp','/etc/kubernetes/kubelet.conf','/root/kubelet.conf')
            worker('sed','-i','s@^    client-certificate.*@    client-certificate: /var/lib/kubelet/pki/missing.pem@','/etc/kubernetes/kubelet.conf')
            worker('systemctl','restart','kubelet')
        elif q in ('m12','L7b'):worker('systemctl','disable','--now','containerd')
        else:worker('systemctl','stop','kubelet')
        until(lambda:all(c['status']!='True' for c in get('node/'+W)['status']['conditions'] if c['type']=='Ready'),'worker NotReady',145)
        s['lease']=lease();waiting()
    elif q in ('L24b','J2','L25a'):
        if q=='L25a':
            worker('cp',conf(W),'/root/10-flannel.conflist')
            o=json.loads(worker('cat',conf(W)))
            network=ipaddress.ip_network(get('node/'+W)['spec']['podCIDR'])
            o['plugins'][0]['delegate']['ipam']={'type':'host-local','subnet':str(network),'rangeStart':str(network[2]),'rangeEnd':str(network[2])}
            docker(W,'tee',conf(W),data=json.dumps(o))
            # A single occupied allocation models exhaustion without creating hundreds of Pods.
            name=o['name']
            require('/' not in name and '..' not in name,'Invalid network name')
            marker='/var/lib/cni/networks/'+name+'/'+str(network[2])
            worker('mkdir','-p','/var/lib/cni/networks/'+name)
            worker('touch',marker)
        else:worker('mv','/opt/cni/bin/bridge','/root/bridge')
        time.sleep(4);waiting()
        until(lambda:any(e['reason']=='FailedCreatePodSandBox' and e['involvedObject']['name']=='waiting' for e in get('events','drill')['items']),'failed sandbox',120)
    elif q in ('L2a','L19b','L13a'):
        if q=='L13a':
            k('label','nodes','--all','pool=monitor')
            t=deploy('agent',[container()],'drill',nodeSelector={'pool':'monitor'})['spec'];t.pop('replicas')
            create(resource('DaemonSet','agent','drill','apps/v1',spec=t))
            until(lambda:get('ds/agent','drill')['status']['desiredNumberScheduled']==1,'excluded control plane')
        else:
            k('label','node',W,'disk=ssd');k('taint','node',W,'dedicated=batch:NoSchedule')
            opts={}
            if q=='L19b':
                create(resource('PriorityClass','special',api='scheduling.k8s.io/v1',value=100000,preemptionPolicy='Never'))
                opts['priorityClassName']='special'
            create(deploy('batch',[container()],'drill',nodeSelector={'disk':'ssd'},**opts))
            until(lambda:any(e['reason']=='FailedScheduling' for e in get('events','drill')['items']),'taint rejection')
    elif q in ('L25b','J3','L26b'):
        create(pod('local','drill',nodeName=CP))
        create(pod('remote','drill',[server(port=80)],nodeName=W))
        until(lambda:ready('remote','drill') and ready('local','drill'),'cross-node Pods')
        s['url']='http://'+get('pod/remote','drill')['status']['podIP']+'/'
        until(lambda:request('drill','local',s['url'])=='ok','healthy overlay')
        cp('ip','route','add','blackhole',get('pod/remote','drill')['status']['podIP']+'/32')
        require(not request('drill','local',s['url']),'Fault missing')
    elif q in ('L26a','J28'):
        s['mtu']=int(worker('cat','/sys/class/net/eth0/mtu'))-50
        worker('ip','link','set','flannel.1','mtu',str(s['mtu']+50))
    elif q in ('L28b','J9','L31a'):
        create(pod('web','drill',[server()]))
        o=service('web','drill',type='LoadBalancer' if q=='L31a' else 'NodePort',externalTrafficPolicy='Cluster' if q=='L31a' else 'Local')
        o['spec']['ports'][0]['nodePort']=30080
        remember(s,o);until(lambda:ready('web','drill'),'node port backend')
        s['url']='http://'+nodeIP(CP)+':30080/'
        save(HOME/'node-address',s['url']+'\n')
    elif q=='L21b':
        for n in ('slow','fast'):
            o=resource('StorageClass',n,api='storage.k8s.io/v1',provisioner='kubernetes.io/no-provisioner',volumeBindingMode='Immediate')
            o['metadata']['annotations']={'storageclass.kubernetes.io/is-default-class':'true'}
            create(o)
        create(resource('PersistentVolume','history',spec=dict(storageClassName='slow',capacity={'storage':'64Mi'},accessModes=['ReadWriteOnce'],hostPath={'path':'/training-data'})))
        claim=pvc('history','slow');claim['metadata']['namespace']='drill'
        remember(s,claim);until(lambda:get('pvc/history','drill')['status']['phase']=='Bound','existing binding')
    elif q in ('T4','T5','T6','T12','m2','T23'):
        etcd_tools()
        create(resource('Namespace','shop'))
        create(resource('ConfigMap','release','shop',data={'color':'blue'}))
        s['api']=cp('crictl','ps','-q','--name','kube-apiserver')
        if q in ('T5','T6','T12'):
            cp('etcdctl','--endpoints=https://127.0.0.1:2379','--cacert=/etc/kubernetes/pki/etcd/ca.crt','--cert=/etc/kubernetes/pki/etcd/healthcheck-client.crt','--key=/etc/kubernetes/pki/etcd/healthcheck-client.key','snapshot','save',snap(q))
            patch('cm/release','shop',{'data':{'color':'green'}})
    else:raise RuntimeError('Unknown kind exercise')

def check(q,s):
    active()
    if not health():return False
    if q in ('T4','m2','T23'):
        f=snap(q)
        cp('etcdutl','snapshot','status',f)
        if q=='T23':cp('test','-s','/var/backups/cka/test/member/snap/db')
        return cp('sha256sum',f).split()[0]==cp('cat',f+'.sha256').split()[0] and cp('crictl','ps','-q','--name','kube-apiserver')==s['api']
    if q in ('T5','T6','T12'):
        cp('test','-s','/var/lib/etcd/member/snap/db')
        return get('cm/release','shop')['data']['color']=='blue' and get('pod/etcd-'+CP,'kube-system')['spec']['volumes'] and any(x.get('hostPath',{}).get('path') not in (None,'/var/lib/etcd') and x['name']=='etcd-data' for x in get('pod/etcd-'+CP,'kube-system')['spec']['volumes'])
    if not ready('probe','drill'):return False
    k('-n','drill','exec','probe','--','nslookup','kubernetes.default.svc.cluster.local')
    if q in ('B1','L24a','B2','L30b'):
        if q in ('B2','L30b'):
            k('-n','drill','exec','fresh','--','nslookup','kubernetes.default.svc.cluster.local')
        return get('ds/kube-flannel-ds','kube-flannel')['status']['numberReady']==1
    if q in ('B3','L5b'):return get('svc/kube-dns','kube-system')['metadata']['uid']==s['dns']
    if q in ('L32a','J11'):return 'forward . 127.0.0.1' not in get('cm/coredns','kube-system')['data']['Corefile'] and rolled('coredns','kube-system',get('deploy/coredns','kube-system')['spec']['replicas'])
    if q in ('L8b','B6'):return ready('waiting','drill') and bool(cp('crictl','ps','--name','kube-scheduler','-q'))
    if q in ('B5','L28a','J7'):
        return get('ds/kube-proxy','kube-system')['status']['numberReady']==(1 if q=='B5' else 2) and request('drill','probe','http://site/')=='ok'
    if q in ('L7a','L7b','m12','T8','L11b'):
        return ready('waiting','drill') and s['lease']!=lease() and worker('systemctl','is-active','kubelet')=='active' and worker('systemctl','is-active','containerd')=='active'
    if q in ('L24b','J2','L25a'):
        return ready('waiting','drill') and bool(k('-n','drill','exec','waiting','--','nslookup','kubernetes.default.svc.cluster.local'))
    if q=='L13a':return get('ds/agent','drill')['status']['numberReady']==2
    if q in ('L2a','L19b'):
        t=get('deploy/batch','drill')['spec']['template']['spec']
        return rolled('batch','drill') and t['nodeSelector']=={'disk':'ssd'} and any(a['key']=='dedicated' and a.get('value')=='batch' and a['effect']=='NoSchedule' for a in t['tolerations']) and any(a['key']=='dedicated' for a in get('node/'+W)['spec']['taints'])
    if q in ('L25b','J3','L26b'):return request('drill','local',s['url'])=='ok'
    if q in ('L26a','J28'):return int(worker('cat','/sys/class/net/flannel.1/mtu'))==s['mtu']
    if q in ('L28b','J9','L31a'):
        o=get('svc/web','drill')
        return same(o,s) and o['spec']['ports'][0]['nodePort']==30080 and (q!='L31a' or (HOME/'response').read_text().strip()=='ok') and call('curl','--max-time','4','-fsS',s['url'])=='ok'
    if q=='L21b':
        names=[o['metadata']['name'] for o in get('sc')['items'] if o['metadata'].get('annotations',{}).get('storageclass.kubernetes.io/is-default-class')=='true']
        o=get('pvc/history','drill')
        return names==['fast'] and same(o,s) and o['spec']['volumeName']=='history' and get('sc/slow')['provisioner']=='kubernetes.io/no-provisioner'
    if q in ('T1','T2','T3','m1','B4','L8a','L9a','L9b'):
        return '--etcd-servers=https://127.0.0.1:2379' in cp('cat',API) and '--etcd-cafile=/etc/kubernetes/pki/etcd/ca.crt' in cp('cat',API)
    return False


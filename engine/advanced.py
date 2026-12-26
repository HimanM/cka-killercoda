"""Independent two-node exercises. DNS and etcd are private copies, never the cluster's own services."""
import field
import evidence
import scenarios
import base64
import json
import os
from pathlib import Path
import pwd
import re
import subprocess
import time
from exam import HOME, call, get, k, save
from workloads import (container, create, deploy, ns_init, pod, ready, require, resource,
                       rolled, server, service, until)
from native_control import preflight, RESCUE

IDS='W22 W23 W24 W25 W26 A30 A31 A32 D18 D19 D20 D21 J33 J34 T29'.split()+evidence.IDS+field.IDS+scenarios.IDS
HOST='kubernetes.io/hostname'
TAINT='node-role.kubernetes.io/control-plane'
RBAC='rbac.authorization.k8s.io/v1'
REQUIRED='requiredDuringSchedulingIgnoredDuringExecution'
CFG=Path('/home/learner/.kube/config')
SCHED='audit-scheduler'
PORTS='127.0.0.1:16379,127.0.0.1:16389,127.0.0.1:16399'

def uid(obj):
    return obj['metadata']['uid']

def put(o,s):
    s['uid']=uid(create(o))

def setup(q,s):
    if q in scenarios.IDS:return scenarios.setup(q,s)
    if q in field.IDS:return field.setup(q,s)
    if q in evidence.IDS:return evidence.setup(q,s)
    if q[0]=='W':
        ns_init(s,'studio')
        c=server()
        if q in ('W22','W23'):
            s['peers']=uid(create(service('peers','studio',80,8080,{'app':'old' if q=='W22' else 'ledger'},clusterIP='None')))
            create(pod('client','studio'))
            sp=deploy('ledger',[c],'studio',2)['spec']
            sp.update(serviceName='peers',updateStrategy={'type':'RollingUpdate','rollingUpdate':{'partition':1 if q=='W23' else 0}})
            put(resource('StatefulSet','ledger','studio','apps/v1',spec=sp),s)
            until(lambda:all(ready('ledger-'+i,'studio') for i in '01') and ready('client','studio'),'ledger and client')
            s['first']=uid(get('pod/ledger-0','studio'))
            if q=='W23':
                k('-n','studio','set','env','sts/ledger','TRACK=blue')
                until(lambda:ready('ledger-1','studio') and env('ledger-1')=='blue' and env('ledger-0')!='blue','staged update')
            return
        if q=='W24':
            c['readinessProbe']['httpGet']['path']='/absent'
            s['edge']=uid(create(service('edge','studio')))
        if q=='W25':
            c['livenessProbe']=dict(tcpSocket=dict(port=8099),periodSeconds=5,failureThreshold=2)
        if q=='W26':
            c['command'][-1]='sleep 12; '+c['command'][-1]
            c['livenessProbe']=dict(httpGet=dict(path='/health',port=8080),periodSeconds=3,failureThreshold=2)
        o=deploy('edge',[c],'studio')
        s['command']=c['command']
        s['ready']=c['readinessProbe']
        put(o,s)
        until(lambda:any('Unhealthy'==e.get('reason') and e['involvedObject']['name'].startswith('edge-') for e in get('events','studio')['items']),'probe failure')
    elif q[0]=='D':
        ns_init(s,'placement')
        if q in ('D20','D21'):
            return scheduler(q,s)
        if q=='D18':
            s['cache']=uid(create(pod('cache','placement',labels={'role':'cache'})))
            until(lambda:ready('cache','placement'),'cache Pod')
            affinity={'podAffinity':{REQUIRED:[dict(topologyKey=HOST,labelSelector={'matchLabels':{'role':'old'}})]}}
            put(deploy('reader',[container()],'placement',affinity=affinity),s)
        else:
            o=deploy('reader',[container()],'placement',4)
            o['spec']['template']['spec']['tolerations']=[dict(key=TAINT,operator='Exists',effect='NoSchedule')]
            # Start with no Pods to balance by hand. The task activates all four at once.
            o['spec']['replicas']=0
            put(o,s)
    elif q[0]=='J':
        dns(q,s)
    elif q[0]=='A':
        identity(q,s)
    elif q=='T29':
        preflight(s)
        import secondary
        RESCUE.mkdir(mode=0o700,exist_ok=False)
        ps=secondary.launch('T13',s)
        try:
            until(lambda:all(p.poll() is None for p in ps) and len(status())==3 and secondary.ctl('put','marker','before')=='OK','three healthy voters',45)
            rows=status()
            s['voters']=sorted([r['Status']['header']['member_id'] for r in rows])
            s['leader']=rows[0]['Status']['leader']
            s['id']=rows[0]['Status']['header']['cluster_id']
            require(s['leader'] in s['voters'],'No elected leader')
        except BaseException:
            for p in ps:
                if p.poll() is None:p.terminate()
            raise

def status():
    return json.loads(call('etcdctl','--endpoints='+PORTS,'--command-timeout=4s','endpoint','status','-w','json',seconds=10))

def env(name):
    return k('-n','studio','exec',name,'--','printenv','TRACK') if any(e['name']=='TRACK' for e in get('pod/'+name,'studio')['spec']['containers'][0].get('env',[])) else ''

def lookup(ns,name):
    try:
        return k('exec','-n',ns,'client','--','nslookup',name+'.')
    except RuntimeError:
        return ''

def dns(q,s):
    n='lookup'
    ns_init(s,n)
    base=get('deploy/coredns','kube-system')['spec']['template']['spec']['containers'][0]
    # A separate deployment and ClusterIP serve only the lab client.
    create(resource('ServiceAccount','resolver',n))
    role='system:coredns'
    require(get('clusterrole/'+role),'Expected CoreDNS role')
    create(resource('ClusterRoleBinding','cka-lookup-reader',api=RBAC,
        subjects=[dict(kind='ServiceAccount',name='resolver',namespace=n)],
        roleRef=dict(apiGroup='rbac.authorization.k8s.io',kind='ClusterRole',name=role)))
    s['file']='.:53 {\n    errors\n    log\n    ready\n    kubernetes cluster.local in-addr.arpa ip6.arpa\n    cache 5\n    reload\n}\n'
    text=s['file'].replace('cluster.local','old.local') if q=='J33' else s['file']
    create(resource('ConfigMap','coredns',n,data={'Corefile':text}))
    c=dict(name='dns',image=base['image'],args=['-conf','/etc/coredns/Corefile'],
        readinessProbe=dict(httpGet=dict(path='/ready',port=8181),periodSeconds=2),
        volumeMounts=[dict(name='config',mountPath='/etc/coredns',readOnly=True)])
    create(deploy('coredns',[c],n,serviceAccountName='resolver',volumes=[{'name':'config','configMap':{'name':'coredns'}}]))
    svc=service('kube-dns',n,53,53,{'app':'legacy' if q=='J34' else 'coredns'})
    svc['spec']['ports']=[dict(name=p.lower(),port=53,protocol=p,targetPort=53) for p in ('TCP','UDP')]
    obj=create(svc)
    s['dns']=uid(obj)
    s['orders']=uid(create(service('orders',n)))
    create(deploy('orders',[server()],n))
    put(pod('client',n,dnsPolicy='None',dnsConfig={'nameservers':[obj['spec']['clusterIP']],'searches':['lookup.svc.cluster.local','svc.cluster.local','cluster.local']}),s)
    until(lambda:ready('client',n) and rolled('orders',n) and rolled('coredns',n),'isolated resolver and clients')
    ip=get('svc/orders',n)['spec']['clusterIP']
    require(k('-n',n,'exec','client','--','wget','-T','3','-qO-','http://'+ip)=='ok','Direct baseline failed')
    require(ip not in lookup(n,'orders.lookup.svc.cluster.local'),'Expected resolution incident')

def scheduler(q,s):
    n='placement'
    s['default_lock']=uid(get('lease/kube-scheduler','kube-system'))
    image=get('pod/kube-scheduler-controlplane','kube-system')['spec']['containers'][0]['image']
    require(image.split('/')[-1].startswith('kube-scheduler:'),'Expected kubeadm scheduler image')
    create(resource('ServiceAccount',SCHED,n))
    for i,role in enumerate(['system:kube-scheduler','system:volume-scheduler']):
        create(resource('ClusterRoleBinding','cka-audit-'+str(i),api=RBAC,
          subjects=[dict(kind='ServiceAccount',name=SCHED,namespace=n)],
          roleRef=dict(apiGroup='rbac.authorization.k8s.io',kind='ClusterRole',name=role)))
    k('-n',n,'create','role','election','--verb=create,get,update,patch,list,watch','--resource=leases.coordination.k8s.io')
    k('-n',n,'create','rolebinding','election','--role=election','--serviceaccount=placement:'+SCHED)
    config='''apiVersion: kubescheduler.config.k8s.io/v1
kind: KubeSchedulerConfiguration
leaderElection:
  leaderElect: true
  resourceNamespace: placement
  resourceName: audit-lock
profiles:
  - schedulerName: audit-scheduler
'''
    c=dict(name='scheduler',image=image,command=['kube-scheduler','--config=/etc/scheduler/config.yaml','--bind-address=127.0.0.1','--secure-port=0','--authentication-skip-lookup=true'],volumeMounts=[dict(name='config',mountPath='/etc/scheduler')])
    d=deploy(SCHED,[c],n,2,serviceAccountName=SCHED,volumes=[dict(name='config',configMap={'name':SCHED})])
    put(pod('invoice',n,schedulerName=SCHED),s)
    if q=='D20':
        save(HOME/'scheduler.yaml',config.replace('audit-scheduler','REPLACE_PROFILE').replace('audit-lock','REPLACE_LOCK'))
        save(HOME/'deployment.yaml',k('create','-f','-','--dry-run=client','-o','yaml',data=json.dumps(d)))
    else:
        create(resource('ConfigMap',SCHED,n,data={'config.yaml':config}))
        create(d)
        until(lambda:ready('invoice',n) and rolled(SCHED,n,2),'standby and active scheduler')
        s['holder']=get('lease/audit-lock',n)['spec']['holderIdentity']
        s['lock']=uid(get('lease/audit-lock',n))
        s['standby']=[uid(o) for o in get('pods',n)['items'] if o['metadata']['name'].startswith(SCHED+'-') and not s['holder'].startswith(o['metadata']['name']+'_')]
        require(s['holder'] and len(s['standby'])==1,'Election has not stabilized')

def identity(q,s):
    preflight(s)
    ns_init(s,'reports')
    if q=='A30':
        return
    require(not CFG.parent.parent.exists() and not CFG.parent.parent.is_symlink(),'Existing learner home')
    call('useradd','--create-home','--shell','/bin/bash','learner')
    if q=='A31':
        k('-n','reports','create','role','reader','--resource=pods','--verb=get,list')
        k('-n','reports','create','rolebinding','reader','--role=reader','--user=reporter')
        d=HOME/'access'
        d.mkdir(mode=0o700)
        call('openssl','req','-new','-nodes','-newkey','rsa:2048','-subj','/CN=reporter','-keyout',str(d/'client.key'),'-out',str(d/'client.csr'))
        call('openssl','x509','-req','-in',str(d/'client.csr'),'-CA','/etc/kubernetes/pki/ca.crt','-CAkey','/etc/kubernetes/pki/ca.key','-set_serial',str(int.from_bytes(os.urandom(16),'big')),'-days','1','-out',str(d/'client.crt'))
        save(d/'endpoint',k('config','view','--minify','-o','jsonpath={.clusters[0].cluster.server}'))
    else:
        config=get('cm/kubeadm-config','kube-system')['data']['ClusterConfiguration']
        address=k('config','view','--minify','-o','jsonpath={.clusters[0].cluster.server}').split('://',1)[1].rstrip('/')
        config=re.sub(r'(?m)^controlPlaneEndpoint:.*$','',config)
        save(HOME/'cluster.yaml',config.rstrip()+'\ncontrolPlaneEndpoint: '+json.dumps(address)+'\n')
        s['original']=Path('/etc/kubernetes/admin.conf').stat().st_mtime_ns

def check_identity(q,s):
    if q=='A30':
        csr=get('csr/iris')
        crt=(HOME/'iris.crt').read_bytes()
        if csr['spec'].get('expirationSeconds')!=3600:return False
        if csr['spec']['signerName']!='kubernetes.io/kube-apiserver-client' or csr['spec']['usages']!=['client auth'] or base64.b64decode(csr['status']['certificate'])!=crt:return False
        key=HOME/'iris.key'
        subject=call('openssl','x509','-in',str(HOME/'iris.crt'),'-noout','-subject','-nameopt','RFC2253')
        return (subject=='subject=CN=iris' and key.stat().st_mode & 0o077==0 and
            call('openssl','pkey','-in',str(key),'-pubout','-passin','pass:')==call('openssl','x509','-in',str(HOME/'iris.crt'),'-pubkey','-noout'))
    if not CFG.is_file() or CFG.is_symlink() or CFG.stat().st_uid!=pwd.getpwnam('learner').pw_uid or CFG.stat().st_mode&0o777!=0o600:return False
    def learner(*args):
        return call('runuser','-u','learner','--','env','-u','KUBECONFIG','HOME=/home/learner','kubectl','--request-timeout=6s',*args)
    data=json.loads(learner('config','view','--minify','--raw','-o','json'))
    cred=data['users'][0]['user']
    if set(cred)!={'client-key-data','client-certificate-data'}:return False
    cl=data['clusters'][0]['cluster']
    if cl.get('insecure-skip-tls-verify') or base64.b64decode(cl['certificate-authority-data'])!=Path('/etc/kubernetes/pki/ca.crt').read_bytes():return False
    who=json.loads(learner('auth','whoami','-o','json'))['status']['userInfo']['username']
    if q=='A31':
        denied=subprocess.run(['runuser','-u','learner','--','env','-u','KUBECONFIG','HOME=/home/learner','kubectl','auth','can-i','list','secrets'],capture_output=True,text=True,timeout=10)
        return (denied.returncode==1 and denied.stdout.strip()=='no' and who=='reporter' and data['current-context']=='reports' and data['contexts'][0]['context']['namespace']=='reports'
             and learner('auth','can-i','list','pods')=='yes' and learner('get','pods','-o','name')==k('-n','reports','get','pods','-o','name'))
    master=Path('/etc/kubernetes/admin.conf')
    return (who=='kubernetes-admin' and master.stat().st_mtime_ns==s['original'] and CFG.read_bytes()==(HOME/'issued/admin.conf').read_bytes()
            and CFG.read_bytes()!=master.read_bytes() and json.loads(learner('get','ns/kube-system','-o','json'))['metadata']['uid']==s['cluster'])

def check(q,s):
    if q in scenarios.IDS:return scenarios.check(q,s)
    if q in field.IDS:return field.check(q,s)
    if q in evidence.IDS:return evidence.check(q,s)
    if q.startswith('A'):return check_identity(q,s)
    if q=='T29':
        import secondary
        rows=status()
        hs=[r['Status']['header'] for r in rows]
        leaders={r['Status']['leader'] for r in rows}
        return (len(leaders)==1 and leaders.pop() in set(s['voters'])-{s['leader']} and
            all(h['cluster_id']==s['id'] for h in hs) and sorted(h['member_id'] for h in hs)==s['voters'] and
            secondary.ctl('get','marker','--print-value-only')=='before' and secondary.ctl('get','handoff','--print-value-only')=='done')
    if q[0]=='J':
        n='lookup'
        dns=get('svc/kube-dns',n)
        conf=get('cm/coredns',n)['data']['Corefile']
        return (uid(dns)==s['dns'] and uid(get('svc/orders',n))==s['orders'] and uid(get('pod/client',n))==s['uid'] and dns['spec']['selector']=={'app':'coredns'}
            and 'kubernetes cluster.local' in ' '.join(conf.split()) and rolled('coredns',n)
            and get('svc/orders',n)['spec']['clusterIP'] in lookup(n,'orders.lookup.svc.cluster.local')
            and get('svc/kubernetes','default')['spec']['clusterIP'] in lookup(n,'kubernetes.default.svc.cluster.local')
            and k('exec','-n',n,'client','--','wget','-T','4','-qO-','http://orders.lookup.svc.cluster.local/')=='ok')
    if q in ('D20','D21'):
        n='placement'
        invoice=get('pod/invoice',n)
        lease=get('lease/audit-lock',n)['spec']
        h=lease['holderIdentity']
        if not h or uid(get('lease/kube-scheduler','kube-system'))!=s['default_lock']:return False
        if q=='D21':
            if uid(get('lease/audit-lock',n))!=s['lock']:return False
            if not set(s['standby']).issubset(uid(o) for o in get('pods',n)['items']):return False
            if get('pod/'+s['holder'].split('_')[0],n,True):return False
        if q=='D21' and (s['holder']==h or (HOME/'first-holder').read_text().strip()!=s['holder']):return False
        if not (uid(invoice)==s['uid'] and ready('invoice',n) and rolled(SCHED,n,2) and ready(h.split('_')[0],n)):return False
        cfg=get('cm/'+SCHED,n)['data']['config.yaml']
        if not all(re.search(r'\b'+a+r':\s*'+b+r'\b',cfg) for a,b in [('schedulerName',SCHED),('resourceName','audit-lock'),('resourceNamespace',n),('leaderElect','true')]):return False
        time.sleep(4)
        now=get('lease/audit-lock',n)['spec']
        return h.startswith(SCHED+'-') and h==now['holderIdentity'] and now['renewTime']>lease['renewTime']
    if q[0]=='D':
        n='placement'
        d=get('deploy/reader',n)
        ps=d['spec']['template']['spec']
        if uid(d)!=s['uid'] or not rolled('reader',n,1 if q=='D18' else 4) or 'nodeName' in ps or 'nodeSelector' in ps:return False
        pods=[p for p in get('pods',n)['items'] if p['metadata'].get('labels',{}).get('app')=='reader' and 'deletionTimestamp' not in p['metadata']]
        nodes=[p['spec']['nodeName'] for p in pods]
        if q=='D18':
            term=ps['affinity']['podAffinity'][REQUIRED]
            return (uid(get('pod/cache',n))==s['cache'] and term==[dict(topologyKey=HOST,labelSelector={'matchLabels':{'role':'cache'}})] and nodes==[get('pod/cache',n)['spec']['nodeName']])
        return any(x.get('key')==TAINT and x.get('effect')=='NoSchedule' and x.get('operator')=='Exists' for x in ps.get('tolerations',[])) and sorted(nodes)==['controlplane','controlplane','node01','node01'] and ps['topologySpreadConstraints']==[dict(maxSkew=1,topologyKey=HOST,whenUnsatisfiable='DoNotSchedule',labelSelector={'matchLabels':{'app':'reader'}})]
    n='studio'
    if q in ('W22','W23'):
        sts=get('sts/ledger',n)
        if uid(get('svc/peers',n))!=s['peers'] or uid(sts)!=s['uid'] or sts['status'].get('readyReplicas')!=2 or sts['spec']['replicas']!=2:return False
        if q=='W22':
            return (uid(get('pod/ledger-0',n))==s['first'] and get('svc/peers',n)['spec']['selector']=={'app':'ledger'}
                    and all(get('pod/ledger-'+i,n)['status']['podIP'] in lookup(n,'ledger-'+i+'.peers.studio.svc.cluster.local') for i in '01'))
        return (sts['spec']['updateStrategy']['rollingUpdate']['partition']==0 and sts['status']['currentRevision']==sts['status']['updateRevision']
                and all(env('ledger-'+i)=='blue' for i in '01'))
    d=get('deploy/edge',n)
    if uid(d)!=s['uid'] or not rolled('edge',n):return False
    c=d['spec']['template']['spec']['containers'][0]
    if c.get('command')!=s['command'] or c['image']!='busybox:1.36':return False
    if q=='W24':
        if uid(get('svc/edge',n))!=s['edge']:return False
        if not any(ep.get('conditions',{}).get('ready') and sl['metadata']['labels'].get('kubernetes.io/service-name')=='edge' for sl in get('endpointslices',n)['items'] for ep in sl.get('endpoints',[])):return False
    else:
        actual=c['readinessProbe']
        if any(actual.get(key)!=value for key,value in s['ready'].items() if key!='httpGet'):return False
        if any(actual['httpGet'].get(key)!=value for key,value in s['ready']['httpGet'].items()):return False
    name,action,period,timeout,count={'W24':('readinessProbe','httpGet',7,2,3),'W25':('livenessProbe','tcpSocket',9,2,4),'W26':('startupProbe','httpGet',4,1,10)}[q]
    pr=c[name]
    if pr.get('initialDelaySeconds',0)>0 or pr.get('successThreshold',1)!=1:return False
    if pr[action]['port']!=8080 or (action=='httpGet' and pr[action]['path']!='/health'):return False
    if q=='W26':
        live=c['livenessProbe']
        if (live['periodSeconds'],live['failureThreshold'],live['httpGet']['path'],live['httpGet']['port'])!=(3,2,'/health',8080):return False
        if not any(p.get('status',{}).get('containerStatuses',[{}])[0].get('started') for p in get('pods',n)['items'] if p['metadata']['labels'].get('app')=='edge' and not p['metadata'].get('deletionTimestamp')):return False
    return (pr['periodSeconds'],pr['timeoutSeconds'],pr['failureThreshold'])==(period,timeout,count)

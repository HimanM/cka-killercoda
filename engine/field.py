"""Live evidence, identity and workload exercises for one fresh lab per attempt."""
import base64
import json
import secrets
import subprocess
import ipaddress
from exam import HOME, k, call, get, save
from workloads import (container, create, deploy, ns_init, pod, ready, require, resource,
                       rolled, server, service, until, BUSY)
from evidence import answer, uid, worker_hostname, has_event

IDS = 'F12 F13 F14 F15 A33 A34 A35 T34 T35 S14 S15 S16 S17 W27 W28 W29 W30 W31 W32 W33 W34 W35 D22 D23 N29 N30'.split()
NS = 'studio'
NG = 'nginx:1.27'
APP = 'report'
HOST = 'kubernetes.io/hostname'
CONTROL = 'node-role.kubernetes.io/control-plane'
ROLE = 'rbac.authorization.k8s.io/v1'
REQ = 'requiredDuringSchedulingIgnoredDuringExecution'


def put(o):
    return uid(create(o))


def fetch(key):
    return get(key,NS)


def run(name,*args):
    return k('-n',NS,'exec',name,'--',*args)


def logs(name):
    return k('-n',NS,'logs',name)


def pods(app):
    return json.loads(k('-n',NS,'get','pods','-l','app='+app,'-o','json'))['items']


def seen(app,reason):
    return any(c.get('state',{}).get('waiting',{}).get('reason')==reason
               for p in pods(app) for c in p.get('status',{}).get('containerStatuses',[]))


def stored(s,key):
    return uid(fetch(key))==s[key]


def keep(s,key,o):
    s[key]=put(o)


def manifest(name,o):
    # JSON is valid YAML. Use the API client's YAML printer when possible.
    save(HOME/name, k('create','--dry-run=client','--validate=false','-f','-','-o','yaml',
                      data=json.dumps(o))+'\n')


def wait_for_dns(client, service_name):
    # Early kubeadm clusters can have Ready nodes before CoreDNS serves records.
    address=fetch('svc/'+service_name)['spec']['clusterIP']
    fqdn=service_name+'.'+NS+'.svc.cluster.local'
    until(lambda:address in run(client,'nslookup',fqdn).split(),'DNS record for '+fqdn,180)


def metrics(s):
    import os
    from native_control import playground
    require(playground() or (os.getenv("GITHUB_ACTIONS")=="true" and s["context"]=="kind-p6"),
            "Use the disposable hosted lab for this metrics exercise")
    if not get('apiservice/v1beta1.metrics.k8s.io',optional=True):
        url='https://github.com/kubernetes-sigs/metrics-server/releases/download/v0.9.2/components.yaml'
        path=HOME/'metrics-lab.yaml'
        call('curl','-fsSL','--retry','3',url,'-o',str(path),seconds=120)
        call('sha256sum','-c','-',data='2c8b89d78dadd8e0b73c8d00a684d5e5e067f622616ef0f6af9b0278638cf504  '+str(path)+'\n')
        # Only this disposable cluster uses self-signed kubelet serving certs.
        k('create','-f','-',data=path.read_text().replace('- --secure-port=', '- --kubelet-insecure-tls\n        - --secure-port='))
    create(pod('meter',NS,[container(cmd='yes >/dev/null',resources={'limits':{'cpu':'200m'}})]))
    def capture():
        nodes=k('top','nodes','--no-headers')
        tasks=k('top','pods','-A','--no-headers')
        if len(nodes.splitlines())<2 or 'meter' not in tasks or 'kube-system' not in tasks:return False
        # Memory percentage and CPU percentage are independent of absolute use.
        n=[r.split() for r in nodes.splitlines()]
        p=[r.split() for r in tasks.splitlines()]
        if not all(r[3].endswith('Mi') for r in n) or not all(r[2].endswith('m') for r in p):return False
        s['mem']=s['context']+','+sorted(n,key=lambda r:(-int(r[3][:-2]),r[0]))[0][0]
        winner=sorted(p,key=lambda r:(-int(r[2][:-1]),r[0],r[1]))[0]
        s['cpu']=winner[1]+','+winner[0]
        save(HOME/'nodes.top',nodes+'\n')
        save(HOME/'pods.top',tasks+'\n')
        return True
    until(capture,'Metrics API sample including the meter Pod',300)


def setup(q,s):
    if q in ('A35','T34','T35'):
        import maintenance
        return maintenance.setup(q,s)
    if q.startswith('S'):
        import volumes
        return volumes.setup(q,s)
    ns_init(s,NS)
    token=secrets.token_hex(5)
    s['token']=token
    if q=='F12':metrics(s)
    elif q=='F13':
        s['port']=8080+secrets.randbelow(900)
        keep(s,'pod/shop',pod('shop',NS,labels={'app':'shop','application':'cart-'+token}))
        keep(s,'svc/shop',service('shop',NS,target=s['port']))
    elif q=='F14':
        lines=['INFO open '+token,'DEBUG ERROR is a label','ERROR stale '+token,
               'WARN retry','INFO sent','ERROR stale '+token,'INFO close']
        keep(s,'pod/events',pod('events',NS,[container(cmd="printf '%s\\n' "+' '.join("'"+r+"'" for r in lines)+'; sleep 7200')]))
        until(lambda:ready('events',NS) and logs('events').splitlines()==lines,'complete log stream')
        s['lines']=lines
    elif q=='F15':
        keep(s,'deploy/web',deploy('web',[server()],NS,3))
        create(pod('other',NS))
        until(lambda:rolled('web',NS,3) and ready('other',NS),'three web IPs and a decoy')
        s['ips']=addresses()
    elif q=='A33':
        ns_init(s,'review')
    elif q=='A34':
        k('-n',NS,'create','sa','observer')
        s['role']=put(resource('ClusterRole','cka-inventory',api=ROLE,
                       rules=[dict(apiGroups=[''],resources=['deployments'],verbs=['get','delete'])]))
        k('create','clusterrolebinding','cka-inventory','--clusterrole=cka-inventory','--serviceaccount=studio:observer')
        s['binding']=uid(get('clusterrolebinding/cka-inventory'))
    elif q=='N29':
        keep(s,'pod/front',pod('front',NS,[server(token)],labels={'track':'live'}))
        keep(s,'svc/front',service('front',NS))
        until(lambda:ready('front',NS),'web server')
        s['service_spec']=fetch('svc/front')['spec']
        wait_for_dns('front','front')
    elif q=='N30':
        create(pod('web',NS,[server()]))
        until(lambda:ready('web',NS),'DNS target')
        s['apiIP']=get('svc/kubernetes','default')['spec']['clusterIP']
        until(lambda:s['apiIP'] in run('web','nslookup','kubernetes.default.svc.cluster.local').split(),'cluster DNS',180)
    elif q=='D22':
        until(lambda:len(get('nodes')['items'])==2,'both nodes')
        cp=next(n for n in get('nodes')['items'] if CONTROL in n['metadata']['labels'])
        require(any(t['key']==CONTROL and t['effect']=='NoSchedule' for t in cp['spec']['taints']),'Expected control-plane taint')
        s['cp']=cp['metadata']['name']
        s['taints']=cp['spec']['taints']
        d=deploy('agent',[container()],NS)
        d['kind']='DaemonSet'
        del d['spec']['replicas']
        keep(s,'ds/agent',d)
        until(lambda:fetch('ds/agent')['status']['numberReady']==1,'worker agent')
    elif q=='D23':
        s['host']=worker_hostname()
        affinity={REQ:{'nodeSelectorTerms':[{'matchExpressions':[dict(key=HOST,operator='In',values=['retired'])]}]}}
        d=deploy('index',[container()],NS,affinity={'nodeAffinity':affinity})
        keep(s,'deploy/index',d)
        until(lambda:has_event(NS,pods('index')[0],'FailedScheduling'),'unschedulable replica')
    else:
        import releases
        releases.setup(q,s)


def addresses():
    return sorted([p['status']['podIP'] for p in pods('web')],key=ipaddress.ip_address)


def policy_ok(q,s):
    local=q=='A33'
    n='review' if local else NS
    sa='reviewer' if local else 'observer'
    name='catalog' if local else 'cka-inventory'
    fetch('sa/'+sa)
    r=get('role/'+name,n) if local else get('clusterrole/'+name)
    b=get('rolebinding/'+name,n) if local else get('clusterrolebinding/'+name)
    if not local and (uid(r)!=s['role'] or uid(b)!=s['binding']):return False
    expected={'pods','services'} if local else {'deployments'}
    verbs={'get','list'} if local else {'get','list','watch'}
    group='' if local else 'apps'
    desired={(res,v) for res in expected for v in verbs}
    grants=set()
    for rule in r['rules']:
        if rule['apiGroups']!=[group] or rule.get('resourceNames') or rule.get('nonResourceURLs'):return False
        grants.update((res,v) for res in rule['resources'] for v in rule['verbs'])
    if grants!=desired or b['roleRef']['kind']!=r['kind'] or b['roleRef']['name']!=name:return False
    if b['subjects']!=[dict(kind='ServiceAccount',name=sa,namespace=NS)]:return False
    actor='--as=system:serviceaccount:studio:'+sa
    def can(ns,v,res):
        t=subprocess.run(['kubectl','auth','can-i',v,res,actor,'-n',ns],text=True,capture_output=True,timeout=12)
        return t.stdout.strip()
    return (all(can(n,v,res)=='yes' for res,v in desired)
            and can(n,'get','secrets')=='no' and can(n,'delete',sorted(expected)[0])=='no'
            and (can(NS,'get','pods')=='no' if local else can('default','list','deployments')=='yes'))


def check(q,s):
    if q in ('A35','T34','T35'):
        import maintenance
        return maintenance.check(q,s)
    if q.startswith('S'):
        import volumes
        return volumes.check(q,s)
    if q=='F12':return answer('memory.txt')==s['mem'] and answer('cpu.txt')==s['cpu']
    if q=='F13':
        return (stored(s,'pod/shop') and stored(s,'svc/shop') and answer('app.txt')=='cart-'+s['token']
                and answer('port.txt')==str(s['port']) and fetch('svc/shop')['spec']['ports'][0]['targetPort']==s['port']
                and fetch('pod/shop')['metadata']['labels']['application']==answer('app.txt'))
    if q=='F14':
        lines=s['lines']
        return (stored(s,'pod/events') and answer('all.log').splitlines()==lines and
                answer('alerts.log').splitlines()==[r for r in lines if r.startswith(('INFO ','ERROR '))]
                and answer('errors.log').splitlines()==[r for r in lines if r.startswith('ERROR ')])
    if q=='F15':
        svc=fetch('svc/web')['spec']
        return (stored(s,'deploy/web') and rolled('web',NS,3) and svc['type']=='ClusterIP' and svc['clusterIP']!='None'
                and svc['selector']=={'app':'web'} and svc['ports'][0]['port']==80 and svc['ports'][0]['targetPort']==8080
                and addresses()==s['ips'] and answer('ips.txt').splitlines()==['IP_ADDRESS']+s['ips'])
    if q in ('A33','A34'):return policy_ok(q,s)
    if q=='N29':
        p=fetch('pod/front')
        if not (stored(s,'pod/front') and stored(s,'svc/front') and p['metadata']['labels'].get('track')=='live'
                and p['metadata']['labels'].get('app')=='front' and ready('front',NS)
                and fetch('svc/front')['spec']==s['service_spec'] and answer('front.txt')==s['token']):
            return False
        # Port forwarding can succeed before the node has the updated Service rules.
        until(lambda:run('front','wget','-T','3','-qO-','http://front.studio.svc.cluster.local')==s['token'],
              'traffic through the original Service',12)
        return True
    if q=='N30':
        svc=fetch('svc/web')['spec']
        if svc['type']!='ClusterIP' or svc['selector']!={'app':'web'} or svc['ports'][0]['targetPort']!=8080 or svc['ports'][0]['port']!=80:return False
        for kind,name,host,ip in [('ReplicaSet','lookup','web.studio.svc.cluster.local',svc['clusterIP']),
                                  ('Deployment','dns','kubernetes.default.svc.cluster.local',s['apiIP'])]:
            obj=fetch(kind.lower()+'/'+name)
            c=obj['spec']['template']['spec']['containers'][0]
            if obj['spec']['replicas']!=2 or obj['status']['readyReplicas']!=2 or c['name']!='tools' or c['image']!=BUSY:return False
            own=[p for p in pods(name) if p['metadata']['ownerReferences'][0]['uid']==uid(obj) or kind=='Deployment']
            if not own or ip not in run(own[0]['metadata']['name'],'nslookup',host).split():return False
            if ip not in answer(name+'.txt').split() or host not in answer(name+'.txt'):return False
        return True
    if q=='D22':
        d=fetch('ds/agent')
        return (stored(s,'ds/agent') and get('node/'+s['cp'])['spec']['taints']==s['taints']
                and d['status']['numberReady']==d['status']['updatedNumberScheduled']==2 and
                any(t.get('key')==CONTROL and t.get('effect')=='NoSchedule' and t.get('operator')=='Exists'
                    for t in d['spec']['template']['spec']['tolerations']))
    if q=='D23':
        spec=fetch('deploy/index')['spec']['template']['spec']
        return (stored(s,'deploy/index') and rolled('index',NS) and not spec.get('nodeName')
                and spec['affinity']['nodeAffinity'][REQ]['nodeSelectorTerms']==[
                    {'matchExpressions':[dict(key=HOST,operator='In',values=[s['host']])]}])
    import releases
    return releases.check(q,s)

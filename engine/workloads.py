"""Namespaced incidents. Create on empty namespaces only, never reset an existing attempt."""
import json,time,subprocess,copy
from exam import k,get,call,HOME,save,ensure_helm
BUSY='busybox:1.36'
def require(ok,msg):
    if not ok:raise RuntimeError(msg)
def until(test,label,seconds=160):
    end=time.monotonic()+seconds
    while True:
        try:
            if test():return
        except (RuntimeError,KeyError,IndexError,subprocess.TimeoutExpired):pass
        if time.monotonic()>end:raise RuntimeError('Setup timed out waiting for '+label)
        time.sleep(3)
def create(o):
    return json.loads(k('create','-f','-','-o','json',data=json.dumps(o)))
def resource(kind,name,ns=None,api='v1',**kw):
    return dict(apiVersion=api,kind=kind,metadata={'name':name,**({'namespace':ns} if ns else {})},**kw)
def ns_init(s,*names):
    require(not any(get('ns/'+n,optional=True) for n in names),'Use a fresh lab. One of the requested namespaces exists.')
    s['cluster']=get('ns/kube-system')['metadata']['uid']
    s['context']=k('config','current-context')
    for n in names:
        s['ns'][n]=create(resource('Namespace',n))['metadata']['uid']
        until(lambda:get('sa/default',n,True),'default ServiceAccount in '+n,80)
def container(name='app',cmd='sleep 7200',**kwargs):
    return dict(name=name,image=BUSY,command=['sh','-c',cmd],**kwargs)
def server(name='ok',port=8080,pname='http'):
    return container('app',f'mkdir -p /www && echo {name} >/www/index.html && cp /www/index.html /www/health && cp /www/index.html /www/api && exec httpd -f -p {port} -h /www',ports=[dict(name=pname,containerPort=port)],readinessProbe=dict(httpGet=dict(path='/',port=port),periodSeconds=2))
def pod(name,ns,cs=None,labels=None,**kwargs):
    o=resource('Pod',name,ns,spec=dict(containers=cs or [container()],**kwargs))
    o['metadata']['labels']=labels or {'app':name}
    return o
def deploy(name,cs,ns='shop',replicas=1,**kwargs):
    t=pod(name,ns,cs,**kwargs)
    return resource('Deployment',name,ns,'apps/v1',spec=dict(replicas=replicas,selector=dict(matchLabels=t['metadata']['labels']),template=dict(metadata=dict(labels=t['metadata']['labels']),spec=t['spec'])))
def service(name,ns='shop',port=80,target=8080,sel=None,**kw):
    return resource('Service',name,ns,spec=dict(selector=sel or {'app':name},ports=[dict(port=port,targetPort=target)],**kw))
def policy(name,ns,labels,types,**kw):
    return resource('NetworkPolicy',name,ns,'networking.k8s.io/v1',spec=dict(podSelector=dict(matchLabels=labels),policyTypes=types,**kw))
def ready(name,n='shop'):
    return any(c['type']=='Ready' and c['status']=='True' for c in get('pod/'+name,n).get('status',{}).get('conditions',[]))
def rolled(name,n='shop',count=1):
    o=get('deploy/'+name,n);s=o.get('status',{})
    return s.get('observedGeneration')==o['metadata']['generation'] and all(s.get(k)==count for k in ('availableReplicas','updatedReplicas','replicas')) and o['spec']['replicas']==count
def request(n,client,url,header=None):
    p=subprocess.run(['kubectl','--request-timeout=8s','-n',n,'exec',client,'--','wget','-T','3','-qO-',*(['--header',header] if header else []),url],capture_output=True,text=True,timeout=12)
    return p.stdout.strip() if p.returncode==0 else ''
def denied(n,client,url):
    p=subprocess.run(['kubectl','--request-timeout=8s','-n',n,'exec',client,'--','wget','-T','3','-O-',url],capture_output=True,text=True,timeout=12)
    return p.returncode!=0 and 'timed out' in p.stderr.lower()
def patch(name,n,changes):
    k('-n',n,'patch',name,'--type=merge','-p',json.dumps(changes))
def remember(s,o):
    s['uid']=create(o)['metadata']['uid']
def same(o,s):return o['metadata']['uid']==s['uid']
def pvc(name,sc=None):
    return resource('PersistentVolumeClaim',name,'shop',spec=dict(accessModes=['ReadWriteOnce'],resources=dict(requests=dict(storage='64Mi')),**({'storageClassName':sc} if sc else {})))
def file(name,obj):
    save(HOME/name,k('create','--dry-run=client','--validate=false','-f','-','-o','yaml',data=json.dumps(obj))+'\n')
def status_of(n):
    return get('pods','shop')['items']
def current(n):
    return next(o for o in status_of(n) if o['metadata']['labels']['app']==n and not o['metadata'].get('deletionTimestamp'))
SERVICES='L4a L4b L27a L27b J1'.split()
POLICIES='L6a L29a L29b J10 J15'.split()
def stage_crash(spec):
    """Record a real exit, then hold its replacement unready for log inspection.

    If the replacement also exits, kubelet GC may remove the only copy of
    --previous while the student is working. The marker is local to this Pod.
    A rollout with a corrected command starts with a clean volume.
    """
    app=next(c for c in spec['containers'] if c['name']=='app')
    fail=app['command'][2]
    spec['volumes']=[dict(name='attempt',emptyDir={})]
    app['volumeMounts']=[dict(name='attempt',mountPath='/attempt')]
    app['command']=['sh','-c','if test -f /attempt/failed; then exec sleep 7200; fi; touch /attempt/failed; '+fail]
    app['readinessProbe']={'exec':{'command':['sh','-c','test ! -f /attempt/failed']},'periodSeconds':3}

def wait_for_previous(target, expected):
    def stable():
        pod=current('checkout') if target.startswith('deploy/') else get('pod/checkout','shop')
        app=next((c for c in pod['status'].get('containerStatuses',[]) if c['name']=='app'),None)
        if not app or app.get('restartCount',0)<1 or app.get('ready'):return False
        if 'running' not in app['state']:return False
        if not app.get('lastState',{}).get('terminated',{}).get('exitCode'):return False
        args=('-n','shop','logs',target,'-c','app','--previous')
        first=k(*args)
        if expected not in first:return False
        time.sleep(1)
        return k(*args)==first
    until(stable,'previous app log after restart',150)

def setup(q,s):
    if q == "B1":
        import native_cni
        return native_cni.setup(s)
    if q == "P6":
        import books
        return books.setup(s)
    if q in ("T25","T11"):
        import native_control
        return native_control.setup(q,s)
    import packaging_labs,recovery
    if q in recovery.IDS:return recovery.setup(q,s)
    if q in packaging_labs.LABS:return packaging_labs.setup(q,s)
    namespaces=['shop']
    if q in SERVICES+POLICIES+['L5a']:namespaces+=['tools']
    if q=='L30a':namespaces+=['team-a','team-b']
    if q in ('L18a','L18b'):ensure_helm()
    ns_init(s,*namespaces)
    if q in EXTRA:return extra_setup(q,s)
    if q in SERVICES:
        name='web' if q=='J1' else 'catalog'
        labels={'app':name,'track':'stable'}
        create(pod(name,'shop',[server(pname='web' if q=='L27b' else 'http')],labels))
        create(pod('probe','tools'))
        selector={'app':'retired'} if q in ('L4a','J1') else dict(labels)
        if q=='L27a':selector['track']='old'
        remember(s,service(name,target={'L4b':8081,'L27b':'http'}.get(q,8080),sel=selector))
        until(lambda:ready('probe','tools') and ready(name) and request('tools','probe','http://'+get('pod/'+name,'shop')['status']['podIP']+':8080/')=='ok','direct backend HTTP')
        require(not request('tools','probe','http://'+name+'.shop/'),'Expected a broken Service')
    elif q=='L5a':
        create(pod('api','shop',[server()]));create(service('api'));create(pod('probe','tools'))
        create(deploy('probe-client',[container('app','while true; do wget -T 2 -O- "$HEALTH_URL"; sleep 3; done',env=[dict(name='HEALTH_URL',value='http://api/')])],'tools'))
        until(lambda:request('tools','probe','http://api.shop/')=='ok','cross-namespace DNS and HTTP')
    elif q in POLICIES+['L30a']:
        create(pod('api','shop',[server()],{'app':'api'}));create(service('api'))
        until(lambda:ready('api'),'API backend')
        if q=='L30a':
            for n,c,r in [('team-a','good','front'),('team-a','bad','other'),('team-b','good','front')]:
                create(pod(c,n,labels={'role':r}))
                until(lambda:ready(c,n),'test client')
            sources=[dict(namespaceSelector=dict(matchLabels={'kubernetes.io/metadata.name':'team-a'})),dict(namespaceSelector={},podSelector=dict(matchLabels={'role':'front'}))]
            remember(s,policy('allow','shop',{'app':'api'},['Ingress'],ingress=[{'from':sources,'ports':[dict(port=8080)]}]))
            until(lambda:request('team-a','bad','http://api.shop/')=='ok','unintended access')
        else:
            create(pod('probe','tools',labels={'role':'client'}))
            create(pod('private','shop',[server('private')]))
            until(lambda:ready('private') and request('tools','probe','http://api.shop/')=='ok','healthy traffic before isolation')
            s['private']=get('pod/private','shop')['status']['podIP']
            create(policy('isolate','shop',{},['Ingress']))
            src=dict(namespaceSelector=dict(matchLabels={'kubernetes.io/metadata.name':'tools'}),podSelector=dict(matchLabels={'role':'client'}))
            create(policy('allow','shop',{'app':'api'},['Ingress'],ingress=[{'from':[src],'ports':[dict(port=8080)]}]))
            # Ingress must not mask an over-broad egress rule. Prove access before isolation.
            create(policy('control','shop',{'app':'private'},['Ingress'],ingress=[{'from':[src],'ports':[dict(port=8080)]}]))
            until(lambda:request('tools','probe','http://'+s['private']+':8080/')=='private','private backend control')
            s['shop_rules']={o['metadata']['name']:o['spec'] for o in get('netpol','shop')['items']}
            create(policy('isolate','tools',{},['Egress']))
            rule={'ports':[dict(port=53,protocol=p) for p in ('TCP','UDP')]}
            if q in ('J10','L29b'):
                rule={'to':[dict(namespaceSelector=dict(matchLabels={'kubernetes.io/metadata.name':'shop'}),podSelector=dict(matchLabels={'app':'api'}))],'ports':[dict(port=8080)]}
            if q!='L6a':create(policy('out','tools',{'role':'client'},['Egress'],egress=[rule]))
            until(lambda:denied('tools','probe','http://'+s['private']+':8080/'),'enforced isolation',70)
            require(not request('tools','probe','http://api.shop/'),'Expected blocked HTTP or DNS')
    elif q=='L1b':
        create(resource('ResourceQuota','slots','shop',spec={'hard':{'count/pods':'3'}}))
        create(deploy('web',[container()],replicas=3))
        until(lambda:rolled('web',count=3),'original replicas')
        patch('deploy/web','shop',{'spec':{'strategy':{'rollingUpdate':{'maxSurge':1,'maxUnavailable':0}},'template':{'metadata':{'labels':{'version':'new'}}}}})
        until(lambda:len(get('rs','shop')['items'])==2,'blocked rollout')
    elif q=='L2b':
        remember(s,pod('job','shop',schedulingGates=[dict(name='queue.example/'+x) for x in ('approved','security')]))
    elif q in ('L3a','T10'):
        checkout=deploy('checkout',[container(cmd='echo config-missing >&2; sleep 4; exit 12'),container('sidecar')])
        stage_crash(checkout['spec']['template']['spec'])
        create(checkout)
        wait_for_previous('deploy/checkout','config-missing')
    elif q=='L3b':
        create(deploy('web',[dict(name='web',image='nginx:cka-lab-no-such-tag')]))
        until(lambda:current('web')['status']['containerStatuses'][0]['state']['waiting']['reason'] in ('ErrImagePull','ImagePullBackOff'),'image failure')
    elif q in ('L10a','L10b'):
        sc=next(x for x in get('sc')['items'] if x['metadata'].get('annotations',{}).get('storageclass.kubernetes.io/is-default-class')=='true' and x.get('volumeBindingMode')=='WaitForFirstConsumer')
        remember(s,pvc('reports',sc['metadata']['name']))
        o=pod('reports','shop',[container(volumeMounts=[dict(name='reports',mountPath='/reports')])],volumes=[dict(name='reports',persistentVolumeClaim=dict(claimName='reports'))])
        if q=='L10a':
            node=next(o for o in get('nodes')['items'] if not o['spec'].get('taints'))
            s['worker']=node['metadata']['labels']['kubernetes.io/hostname']
            o['spec']['nodeName']=node['metadata']['name']
        else:
            o['spec']['volumes'].append(dict(name='cfg',configMap=dict(name='reports-config')))
            o['spec']['containers'][0]['volumeMounts'].append(dict(name='cfg',mountPath='/config'))
        file('reports.yaml',o);create(o)
        if q=='L10b':until(lambda:get('pvc/reports','shop')['status']['phase']=='Bound','provisioned volume')
    elif q=='L11a':
        k('-n','shop','create','sa','audit');k('-n','shop','create','role','audit','--verb=get','--resource=pods')
        k('-n','shop','create','rolebinding','audit','--role=audit','--serviceaccount=shop:audit')
    elif q=='L12a':
        create(deploy('web',[container(resources={'requests':{'cpu':'100m'}}),container('proxy')]))
        k('-n','shop','autoscale','deploy','web','--min=1','--max=3','--cpu=60%')
    elif q=='L13b':
        create(pod('db','shop',[server()]));create(service('db'))
        create(deploy('init-shop',[container()],initContainers=[container('init','until wget -T 2 -qO- http://db:8081; do sleep 2; done')]))
        until(lambda:ready('db') and current('init-shop')['status']['initContainerStatuses'][0]['state'].get('running'),'blocked init')
    elif q=='L14a':
        create(deploy('worker',[container(cmd='dd if=/dev/zero of=/ram/page bs=1M count=24 && sleep 7200',volumeMounts=[dict(name='ram',mountPath='/ram')],resources=dict(requests={'memory':'4Mi'},limits={'memory':'12Mi'}))],volumes=[dict(name='ram',emptyDir=dict(medium='Memory',sizeLimit='32Mi'))]))
        until(lambda:current('worker')['status']['containerStatuses'][0]['lastState']['terminated']['reason']=='OOMKilled','bounded OOM event',100)
    elif q=='L14b':
        create(resource('ConfigMap','settings','shop',data=dict(MODE='dev')))
        create(deploy('web',[container(envFrom=[dict(configMapRef=dict(name='settings'))])]))
        until(lambda:rolled('web'),'initial Pod')
        patch('cm/settings','shop',dict(data=dict(MODE='prod')))
    elif q in ('L18a','L18b'):
        d=HOME/'chart'
        save(d/'Chart.yaml','apiVersion: v2\nname: cd\nversion: 0.1.0\n')
        save(d/'values.yaml','server:\n  replicas: 1\ninstallCRDs: true\n')
        obj=deploy('server',[container()])
        save(d/'templates/server.yaml',json.dumps(obj).replace('"replicas": 1','"replicas": {{ .Values.server.replicas }}'))
        if q=='L18a':call('helm','install','cd',str(d),'-n','shop','--set','servers.replicas=3')
        else:save(d/'templates/crd.yaml','{{ if .Values.installCRDs }}\napiVersion: apiextensions.k8s.io/v1\nkind: CustomResourceDefinition\nmetadata:\n  name: widgets.training.example\nspec:\n  group: training.example\n  names: {kind: Widget, plural: widgets}\n  scope: Namespaced\n  versions:\n    - name: v1\n      served: true\n      storage: true\n      schema:\n        openAPIV3Schema: {type: object}\n{{ end }}\n')
    elif q=='L19a':
        for name,num in [('primary',2),('spare',1)]:
            o=deploy(name,[container()],replicas=num)
            o['spec']['template']['metadata']['labels']['app']='web'
            o['spec']['selector']['matchLabels']['slot']=name
            o['spec']['template']['metadata']['labels']['slot']=name
            if name=='spare':o['spec']['template']['spec']['nodeSelector']={'lab.invalid/slot':'missing'}
            create(o)
        remember(s,resource('PodDisruptionBudget','web','shop','policy/v1',spec=dict(minAvailable=2,selector=dict(matchLabels={'app':'web'}))))
        until(lambda:rolled('primary',count=2),'two healthy replicas')
    elif q=='L20a':
        writer=container('writer','while true; do echo invoice >>/log/file; sleep 3; done',volumeMounts=[dict(name='shared',mountPath='/log')])
        reader=container('reader','touch /log/file; tail -f /log/file',volumeMounts=[dict(name='other',mountPath='/log')])
        create(deploy('logs',[writer,reader],terminationGracePeriodSeconds=2,volumes=[dict(name=n,emptyDir={}) for n in ('shared','other')]))
        s['commands']={c['name']:c['command'] for c in (writer,reader)}
        until(lambda:rolled('logs') and 'invoice' in k('-n','shop','exec','deploy/logs','-c','writer','--','tail','-1','/log/file'),'writer output')
        require(not k('-n','shop','logs','deploy/logs','-c','reader','--tail=5'),'Reader should start silent')
    elif q=='L20b':
        k('label','ns','shop','pod-security.kubernetes.io/enforce=restricted')
        file('rejected.yaml',pod('safe','shop'))
    elif q=='L21a':
        require(not get('pv/exam-reports',optional=True),'Volume already exists')
        remember(s,resource('PersistentVolume','exam-reports',spec=dict(storageClassName='archive',capacity={'storage':'64Mi'},accessModes=['ReadWriteOnce'],persistentVolumeReclaimPolicy='Retain',csi=dict(driver='offline.example',volumeHandle='exam-only'),claimRef=dict(namespace='shop',name='reports',uid='11111111-1111-1111-1111-111111111111'))))
        create(pvc('reports','archive'))
        until(lambda:get('pv/exam-reports')['status']['phase']=='Released','released disk')
    elif q=='L23a':
        obj=deploy('web',[dict(name='web',image='nginx:1.27')])
        save(HOME/'base/web.yaml',json.dumps(obj));save(HOME/'base/kustomization.yaml','resources:\n- web.yaml\n')
        save(HOME/'west/kustomization.yaml','resources:\n- ../base\nnamePrefix: west-\nnamespace: shop\nimages:\n- name: nginx\n  newTag: "1.27"\n')
    else:raise RuntimeError('No workload recipe '+q)

def check(q,s):
    if q == "B1":
        import native_cni
        return native_cni.check(s)
    if q == "P6":
        import books
        return books.check(s)
    if q in ("T25","T11"):
        import native_control
        return native_control.check(q,s)
    import packaging_labs,recovery
    if q in recovery.IDS:return recovery.check(q,s)
    if q in packaging_labs.LABS:return packaging_labs.check(q,s)
    if q in EXTRA:return extra_check(q,s)
    def obj(name):return get(name,'shop')
    def spec(name):return obj('deploy/'+name)['spec']['template']['spec']
    if q in SERVICES:
        name='web' if q=='J1' else 'catalog'
        o=obj('svc/'+name);p=o['spec']['ports'][0]
        if not same(o,s) or p['port']!=80 or (q=='L27b' and p['targetPort']!='web'):return False
        if not o['spec'].get('selector') or not ready(name):return False
        if not all(obj('pod/'+name)['metadata']['labels'].get(key)==v for key,v in o['spec']['selector'].items()):return False
        for attempt in range(2):
            if attempt:time.sleep(1)
            if request('tools','probe','http://'+name+'.shop/')=='ok':return True
        return False
    if q=='L5a':
        return rolled('probe-client','tools') and k('-n','tools','exec','deploy/probe-client','--','printenv','HEALTH_URL')=='http://api.shop/' and 'ok' in k('-n','tools','logs','deploy/probe-client','--tail=10').splitlines()
    if q=='L30a':
        return same(obj('netpol/allow'),s) and request('team-a','good','http://api.shop/')=='ok' and all(denied(n,c,'http://api.shop/') for n,c in [('team-a','bad'),('team-b','good')])
    if q in POLICIES:
        if 'shop_rules' in s:
            if {o['metadata']['name']:o['spec'] for o in get('netpol','shop')['items']}!=s['shop_rules']:return False
            if not ready('private') or obj('pod/private')['status']['podIP']!=s['private']:return False
        rules=[p for o in get('netpol','tools')['items'] for e in o['spec'].get('egress',[]) for p in e.get('ports',[])]
        return (all({'port':53,'protocol':proto} in rules for proto in ('TCP','UDP')) and not get('netpol/isolate','tools')['spec'].get('egress') and not obj('netpol/isolate')['spec'].get('ingress') and request('tools','probe','http://api.shop/')=='ok' and denied('tools','probe','http://'+s['private']+':8080/'))
    if q=='L1b':
        r=obj('deploy/web')['spec']['strategy']['rollingUpdate']
        return obj('quota/slots')['spec']['hard']['count/pods']=='3' and str(r['maxSurge']) in ('0','0%') and r['maxUnavailable']==1 and rolled('web',count=3)
    if q=='L2b':
        o=obj('pod/job')
        return same(o,s) and o['spec']['schedulingGates']==[dict(name='queue.example/security')]
    if q in ('L3a','T10'):
        cs=spec('checkout')['containers']
        return (rolled('checkout') and {c['name'] for c in cs}=={'app','sidecar'}
                and all(c['image']==BUSY for c in cs)
                and (HOME/'previous.log').read_text().strip()=='config-missing')
    if q=='L3b':return rolled('web') and spec('web')['containers'][0]['image']=='nginx:1.27'
    if q in ('L10a','L10b'):
        o=obj('pvc/reports')
        return same(o,s) and o['status']['phase']=='Bound' and ready('reports') and (obj('pod/reports')['spec']['nodeSelector']['kubernetes.io/hostname']==s['worker'] if q=='L10a' else k('-n','shop','exec','reports','--','cat','/config/mode')=='prod')
    if q=='L11a':
        def allows(r):
            p=subprocess.run(['kubectl','auth','can-i','get',*r.split(),'--as=system:serviceaccount:shop:audit','-n','shop'],text=True,capture_output=True,timeout=10)
            return p.stdout.strip()
        return allows('pods')=='yes' and allows('pods --subresource=log')=='yes' and allows('secrets')=='no' and any('pods/log' in rule['resources'] for rule in obj('role/audit')['rules'])
    if q=='L12a':
        return rolled('web') and obj('hpa/web')['spec']['metrics'][0]['resource']['name']=='cpu' and {c['name']:c['resources']['requests']['cpu'] for c in spec('web')['containers']}=={'app':'100m','proxy':'50m'}
    if q=='L13b':return rolled('init-shop') and 'db' in str(spec('init-shop')['initContainers'])
    if q=='L14a':
        c=spec('worker')['containers'][0]
        return rolled('worker') and c['resources']['limits']['memory']=='64Mi' and 'count=24' in str(c['command'])
    if q=='L14b':return rolled('web') and 'settings' in str(spec('web')['containers']) and k('-n','shop','exec','deploy/web','--','printenv','MODE')=='prod'
    if q=='L18a':return rolled('server',count=3) and json.loads(call('helm','get','values','cd','-n','shop','-o','json'))['server']['replicas']==3
    if q=='L18b':
        docs=list(packaging_labs.objects((HOME/'render.yaml').read_text()))
        return len(docs)==1 and docs[0]==json.loads(k('create','--dry-run=client','--validate=false','-f','-','-o','json',data=json.dumps(deploy('server',[container()]))))
    if q=='L19a':
        o=obj('pdb/web')
        return same(o,s) and o['spec']['minAvailable']==2 and o['status']['disruptionsAllowed']>=1 and rolled('spare') and rolled('primary',count=2)
    if q=='L20a':
        cs=spec('logs')['containers']
        if not rolled('logs') or {c['name']:c['command'] for c in cs}!=s['commands']:
            return False
        mounts={next(m['name'] for m in c['volumeMounts'] if m['mountPath']=='/log') for c in cs}
        if len(mounts)!=1:return False
        # A terminating replica may still be chosen by kubectl logs deploy/logs.
        pod=current('logs')['metadata']['name']
        for attempt in range(4):
            if attempt:time.sleep(2)
            if 'invoice' in k('-n','shop','logs',pod,'-c','reader','--tail=5').splitlines():return True
        return False
    if q=='L20b':return ready('safe') and get('ns/shop')['metadata']['labels']['pod-security.kubernetes.io/enforce']=='restricted' and k('-n','shop','exec','safe','--','id','-u')=='1000'
    if q=='L21a':
        pv=get('pv/exam-reports');claim=obj('pvc/reports')
        return same(pv,s) and pv['spec']['claimRef']['uid']==claim['metadata']['uid'] and claim['status']['phase']=='Bound'
    if q=='L23a':
        d=json.loads(k('create','--dry-run=client','-f','-','-o','json',data=k('kustomize',str(HOME/'west'))))
        return d['metadata']['name']=='west-web' and d['metadata']['namespace']=='dev' and d['spec']['template']['spec']['containers'][0]['image']=='nginx:1.29' and (HOME/'base/web.yaml').read_text()==json.dumps(deploy('web',[dict(name='web',image='nginx:1.27')])) and (HOME/'base/kustomization.yaml').read_text()=='resources:\n- web.yaml\n'
    return False

EXTRA=('L1a','L12b','L17a','L15a','L31b','L22a','L6b','L32b','L17b')
def extra_setup(q,s):
    if q=='L1a':
        create(resource('ResourceQuota','budget','shop',spec={'hard':{'requests.cpu':'2100m'}}))
        create(deploy('web',[container(resources={'requests':{'cpu':'900m'}})],replicas=3))
        until(lambda:any(e['reason']=='FailedCreate' for e in get('events','shop')['items']),'quota rejection')
    elif q=='L12b':
        create(deploy('queue',[container()]))
        save(HOME/'queue.yaml','''apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: queue
  namespace: shop
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: queue
  minReplicas: 0
  maxReplicas: 8
  metrics:
    - type: Resource
      resource:
        name: cpu
        target:
          type: Utilization
          averageUtilization: 70
''')
    elif q=='L17a':
        version=dict(name='v1',served=True,storage=True,schema={'openAPIV3Schema':{'type':'object'}})
        create(resource('CustomResourceDefinition','widgets.training.example',api='apiextensions.k8s.io/v1',spec=dict(group='training.example',names=dict(kind='Widget',plural='widgets',singular='widget'),scope='Namespaced',versions=[version])))
        save(HOME/'widget.yaml','apiVersion: training.example/v1alpha1\nkind: Widget\nmetadata:\n  name: blue\n  namespace: shop\n')
    elif q in ('L15a','L31b'):
        create(pod('web','shop',[server()]))
        create(service('web',sel={'app':'wrong'}))
        create(service('other',sel={'app':'web'}))
        def rule(host,svc,path):
            return dict(host=host,http=dict(paths=[dict(path=path,pathType='Prefix',backend=dict(service=dict(name=svc,port=dict(number=80))))]))
        s['other']=rule('other.lab','other','/')
        remember(s,resource('Ingress','store','shop','networking.k8s.io/v1',spec=dict(rules=[rule('stores.lab','web','/shop'),s['other']])))
        create(pod('probe','shop'))
        until(lambda:ready('web') and ready('probe'),'Ingress backends')
    elif q=='L22a':
        d=HOME/'pki';d.mkdir(mode=0o700)
        call('openssl','req','-new','-x509','-newkey','rsa:2048','-nodes','-subj','/CN=training','-days','3','-keyout',str(d/'ca.key'),'-out',str(d/'ca.crt'))
        call('openssl','req','-new','-nodes','-newkey','rsa:2048','-subj','/CN=server','-keyout',str(d/'server.key'),'-out',str(d/'server.csr'))
        save(d/'san','subjectAltName=IP:10.0.0.11\n')
        call('openssl','x509','-req','-in',str(d/'server.csr'),'-CA',str(d/'ca.crt'),'-CAkey',str(d/'ca.key'),'-CAcreateserial','-extfile',str(d/'san'),'-out',str(d/'server.crt'))
        s['ca']=(d/'ca.crt').read_text()
        s['pub']=call('openssl','pkey','-in',str(d/'server.key'),'-pubout')
    elif q=='L6b':
        save(HOME/'events.txt','w2 labels: kubernetes.io/os=linux, pool=batch\noperator Ready. calico-node desired 1 of 2. w1 pool=general.\nw2 CNI ADD failed. calico/node is not running. IP pool free 203. Preserve Linux selection.\n')
        save(HOME/'calico-node.yaml','''apiVersion: apps/v1
kind: DaemonSet
metadata:
  name: calico-node
spec:
  selector:
    matchLabels:
      app: calico-node
  template:
    metadata:
      labels:
        app: calico-node
    spec:
      nodeSelector:
        kubernetes.io/os: linux
        pool: general
      containers:
        - name: calico-node
          image: calico/node:v3.30.0
''')
    elif q=='L32b':
        save(HOME/'bootstrap.txt','API advertises 192.0.2.11 on TCP 6443. Service VIP 10.96.0.1:443 times out. kube-proxy is disabled.\n')
        save(HOME/'values.yaml','kubeProxyReplacement: true\nk8sServiceHost: 10.96.0.1\nk8sServicePort: 443\n')
    elif q=='L17b':
        import hashlib
        require(not get('ns/cert-manager',optional=True) and not get('crd/certificates.cert-manager.io',optional=True),'Existing cert-manager installation')
        path=HOME/'cka-mock/cert-manager.yaml'
        call('curl','-fLsS','--retry','2','https://github.com/cert-manager/cert-manager/releases/download/v1.19.3/cert-manager.yaml','-o',str(path),seconds=100)
        require(hashlib.sha256(path.read_bytes()).hexdigest()=='552bffe019650a33d21ca2fc4f975d6a5f0dbf963bfb6d801073c229366f7cda','Incorrect release')
        call('kubectl','create','-f',str(path),seconds=150)
        until(lambda:all(rolled(name,'cert-manager') for name in ('cert-manager','cert-manager-webhook','cert-manager-cainjector')),'cert-manager',260)
        issuer=resource('Issuer','local','shop','cert-manager.io/v1',spec={'selfSigned':{}})
        until(lambda:get('issuer/local','shop',True) or create(issuer),'issuer webhook')
        create(resource('Certificate','site','shop','cert-manager.io/v1',spec={'secretName':'site-tls','dnsNames':['store.lab'],'issuerRef':{'name':'retired','kind':'Issuer'}}))
def extra_check(q,s):
    if q=='L1a':
        o=get('deploy/web','shop')['spec']
        return o['replicas']==3 and o['template']['spec']['containers'][0]['resources']['requests']['cpu']=='700m' and get('quota/budget','shop')['spec']['hard']['requests.cpu']=='2100m'
    if q=='L12b':
        o=json.loads(k('create','--dry-run=server','-f',str(HOME/'queue.yaml'),'-o','json'))
        return o['spec']['scaleTargetRef']['name']=='queue' and o['spec']['metrics'][0]['external']['metric']['name']=='queue_depth'
    if q=='L17a':return get('widgets.training.example/blue','shop')['apiVersion']=='training.example/v1'
    if q in ('L15a','L31b'):
        o=get('ingress/store','shop')
        r=o['spec']['rules'];path=next(x for x in r if x['host']=='store.lab')['http']['paths'][0]
        return same(o,s) and s['other'] in r and path['path']=='/store' and path['pathType']=='Prefix' and path['backend']['service']==dict(name='web',port=dict(number=80)) and request('shop','probe','http://web/')=='ok'
    if q=='L22a':
        d=HOME/'pki'
        call('openssl','verify','-CAfile',str(d/'ca.crt'),'-verify_ip','10.0.0.12',str(d/'server.crt'))
        return s['ca']==(d/'ca.crt').read_text() and s['pub']==call('openssl','x509','-in',str(d/'server.crt'),'-pubkey','-noout')
    if q=='L6b':
        o=json.loads(k('create','--dry-run=client','-f',str(HOME/'calico-node.yaml'),'-o','json'))
        return o['kind']=='DaemonSet' and o['spec']['template']['spec']['nodeSelector']=={'kubernetes.io/os':'linux'}
    if q=='L32b':
        return dict(line.split(': ',1) for line in (HOME/'values.yaml').read_text().splitlines() if line.strip())==dict(kubeProxyReplacement='true',k8sServiceHost='192.0.2.11',k8sServicePort='6443')
    if q=='L17b':
        o=get('certificate/site','shop')
        return o['spec']['issuerRef']['name']=='local' and any(c['type']=='Ready' and c['status']=='True' for c in o['status']['conditions']) and get('secret/site-tls','shop')['type']=='kubernetes.io/tls'
    return False


"""CKA Field Guide task registry, setup and read-only verification."""
import json,os,subprocess,sys,time,re,base64
from pathlib import Path
import exam as e
import practice
import inputs
from exam import k,get,save,call,HOME,ROOT,TMP
HERE=Path(__file__).resolve().parent
BANK=json.loads((HERE/'questions.json').read_text())
LOOKUP={q.lower():q for q in BANK}
STATE=ROOT/'guide.json'
SETS=json.loads((HERE/'sets.json').read_text())
def prompt(key):
    c=BANK[key]
    out=[key+'   /   '+c['title'],c['prompt'],c.get('note','')]
    if c['mode']=='decision':
        out.insert(1, 'Written checkpoint. Scenario files and resources are not provisioned. Do not change the cluster.')
        out+=[
              c['challenge'],f'Write only the requested words in order, separated by spaces. Use vi ~/{key}.answer']
    elif c['mode']=='fault':
        out+=['Use only the dedicated kind cluster. Run source ~/fault/env in this terminal before working.']
    else:
        out+=['Check object names and namespaces. Allow workloads time to start. Prove runtime behavior separately.']
    out+=[f'Fresh playground after install: startexam {key}\nRead: cat ~/{key}.txt\nVerify: verifyexam {key}\nHint: startexam tip {key}    Solution: startexam help {key}']
    return '\n\n'.join(x for x in out if x)+'\n'

def inspect():
    print('Read-only inventory. No credential data or Secret objects are requested.')
    checks=[['kubectl','version'],['kubectl','config','current-context'],
            ['kubectl','get','nodes','-o','custom-columns=NODE:.metadata.name,KUBELET:.status.nodeInfo.kubeletVersion,CRI:.status.nodeInfo.containerRuntimeVersion,CIDR:.spec.podCIDR'],
            ['kubectl','get','daemonsets','-A','-o','wide'],['kubectl','get','deploy','-A'],
            ['kubectl','get','sc'],['kubectl','get','ingressclass'],['kubectl','get','gatewayclass'],
            ['kubectl','get','apiservice','v1beta1.metrics.k8s.io'],['helm','version','--short'],['docker','version','--format','{{.Server.Version}}']]
    for a in checks:
        print('$',' '.join(a),flush=True)
        try: print(call(*a,seconds=15))
        except (OSError,RuntimeError,subprocess.TimeoutExpired) as err:print('Unavailable:',err)
    for name in ('/etc/cni/net.d','/opt/cni/bin','/etc/kubernetes/manifests'):
        try: print(name,sorted(os.listdir(name)))
        except OSError: print(name,'unavailable on this host')
    print('Plugin files alone do not identify active policy enforcement. Test a permitted and a denied request.')

def primary(q):
    return {'m3':'A4','m4':'P2','m5':'P4','m7':'N5','m8':'S3','m9':'N2','m13':'W7','J32':'N5'}.get(q,q)

def prepare(q,state):
    import advanced
    if q in advanced.IDS:return advanced.setup(q,state)
    c=BANK[q]
    if c['mode']=='kind':
        import nodes
        return nodes.init(q,state)
    if c['mode']=='cluster':
        import workloads
        return workloads.setup(q,state)
    if c['mode']=='gateway':
        import gateway
        return gateway.setup(q,state)
    if c['mode']=='decision':return
    if c['mode']=='fault':
        call('bash',str(HERE/'fault/setup.sh'),q,seconds=900)
        return
    sid=primary(q)
    ns=list(c['spaces'])
    if q=='X16b' and 'shop' not in state['ns']:ns.append('shop')
    if q=='B7' and 'cilium.io/v2' not in k('api-versions').split():raise RuntimeError('Cilium API unavailable. Use a fresh Cilium playground.')
    if ns:
        if state.get('cluster') and state['cluster']!=get('ns/kube-system')['metadata']['uid']:raise RuntimeError('Cluster changed')
        state['cluster']=get('ns/kube-system')['metadata']['uid']
        state['context']=k('config','current-context')
        for n in ns:
            if get('ns/'+n,optional=True):raise RuntimeError('Use a fresh lab. Existing namespace '+n)
        if sid=='S3' and get('pv/db-old',optional=True):raise RuntimeError('Existing db-old. Stop.')
    if sid in ('B8','P1','P2','P8','P13','P15','P16','X11a'):e.ensure_helm()
    for n in ns:
        if state['cluster']!=get('ns/kube-system')['metadata']['uid']:raise RuntimeError('Context changed')
        obj=json.loads(k('create','ns',n,'-o','json'))
        state['ns'][n]=obj['metadata']['uid']
        if n=='restricted7':k('label','ns',n,'pod-security.kubernetes.io/enforce=restricted')
        if any(ob['kind'] in ['Pod','Deployment','DaemonSet','Job','CronJob','StatefulSet'] for ob in c['setup']+c.get('want',[])):
            for i in range(45):
                if get('sa/default',n,True):break
                time.sleep(1)
            else:raise RuntimeError('Default account unavailable')
    state.setdefault('original',{})
    for ob in c['setup']:
        if sid=='m16' and ob['metadata']['name']=='checkout':
            import workloads,copy
            ob=copy.deepcopy(ob)
            workloads.stage_crash(ob['spec'])
        new=json.loads(k('create','-f','-','-o','json',data=json.dumps(ob)))
        if ob['kind'] in ['Service','HorizontalPodAutoscaler','PersistentVolume','Ingress','Pod']:
            state['original'][ob['kind']+'/'+ob['metadata']['name']]=[new['metadata']['uid'],new.get('spec',{}).get('clusterIP')]
    if sid in ('F3','N27','N28','J13','D5','N5','N6','N7','X5a'):
        for n in {ob['metadata']['namespace'] for ob in c['setup'] if ob['kind']=='Pod'}:
            call('kubectl','-n',n,'wait','pod','--all','--for=condition=Ready','--timeout=150s',seconds=165)
    if sid in ('F3','W9','N3'):
        call('kubectl','-n','shop','rollout','status','deploy/web','--timeout=150s',seconds=165)
    if sid=='m16':
        import workloads
        workloads.wait_for_previous('checkout','/missing/settings.ini')
    if sid=='X23a':
        import workloads
        workloads.until(lambda:any(st['restartCount'] for pod in get('pods','shop')['items']
            for st in pod['status'].get('containerStatuses',[])), 'interrupted initialization')
    if sid in ('B8','P1','P8','P13','P15','P16','X11a'):
        d=ROOT/'release';d.mkdir()
        if sid!='P13':
            for f,txt in e.CHART.items():save(d/f,txt)
        if sid=='B8':
            save(d/'old/Chart.yaml','apiVersion: v2\nname: outdated\nversion: 0.1.0\n')
            save(d/'old/templates/config.yaml','apiVersion: v1\nkind: ConfigMap\nmetadata:\n  name: old-courier\n')
            call('helm','install','courier',str(d/'old'),'-n','courier-lab')
        if sid=='P16':
            call('helm','install','pilot',str(d/'agent'),'-n','ops','-f',str(d/'lab.yaml'),'--set-string','image.tag=1.28')
            call('helm','upgrade','pilot',str(d/'agent'),'-n','ops','--reuse-values','--set-string','image.tag=1.29')
    if sid in ('P4','P5','P17','P18'):
        for f in (HERE/'timed/05/base').glob('*.yaml'):save(ROOT/'05/base'/f.name,f.read_text())
        for f,s in c.get('files',{}).items():save(ROOT/'05'/f,s)
    if sid=='P2':
        from packaging_labs import argo_prepare
        argo_prepare(state)
    if sid=='W2':save(HOME/'token','demo-key-only')

def start(sel,yes):
    qs=SETS.get(sel,[sel])
    if STATE.is_file():
        state=json.loads(STATE.read_text())
        if set(qs)<=set(state['ids']):
            for q in qs:print(prompt(q))
            return
    if ROOT.exists() or ROOT.is_symlink():sys.exit('Attempt exists. Use a fresh playground to switch.')
    for path in [HOME/'cka-questions.txt']+[HOME/(q+ext) for q in qs for ext in ('.txt','.answer')]:
        if path.exists() or path.is_symlink():sys.exit('Existing file '+str(path))
    state={'ids':qs,'ns':{},'review':sel in SETS and 5<=int(sel)<=52}
    if BANK[qs[0]]['mode']!='decision':
        c=BANK[qs[0]]
        spaces=[ns for q in qs for ns in BANK[q].get('spaces',[])]
        if 'X16b' in qs and 'shop' not in spaces:spaces.append('shop')
        if c['mode'] in ('cluster','gateway'):print('Fresh disposable Kubernetes lab required. Context:',k('config','current-context'))
        if c['mode']=='gateway':print('Installs Envoy Gateway and Gateway API CRDs on this disposable cluster.')
        if c['mode']=='kind':print('Creates a disposable kind cluster. Faults affect only newly created Docker nodes.')
        if spaces:print('Context:',k('config','current-context'),'New namespaces:',spaces)
        if primary(qs[0])=='S3':print('Creates a dummy cluster-scoped PV db-old. Never mount.')
        if c['mode']=='fault':print('Creates a disposable Docker kind cluster. Faults affect only that cluster.')
        if not yes and input('Disposable playground only. Type START: ')!='START':sys.exit('Cancelled')
    ROOT.mkdir(mode=0o700)
    for q in qs:
        prepare(q,state)
        inputs.validate(q, BANK[q]["mode"], HOME, len(qs) == 1)
        save(HOME/(q+'.txt'),prompt(q))
    save(HOME/'cka-questions.txt','\n'.join(prompt(q) for q in qs))
    save(STATE,json.dumps(state))
    print((HOME/'cka-questions.txt').read_text())

def subset(actual,want):
    if isinstance(want,dict):
        if not isinstance(actual,dict):return False
        if not want:return not actual
        return all(key in actual and subset(actual[key],v) for key,v in want.items())
    if isinstance(want,list):
        if not isinstance(actual,list) or len(actual)!=len(want):return False
        left=actual.copy()
        for w in want:
            for i,a in enumerate(left):
                if subset(a,w):left.pop(i);break
            else:return False
        return True
    return actual==want

def live_workload(sid, obj):
    """Validate the contract and observed output, independent of shell spelling."""
    import copy
    want=copy.deepcopy(BANK[sid]['want'][0])
    job=sid=='W12'
    spec=want['spec']['template']['spec'] if job else want['spec']
    for ct in spec.get('initContainers',[])+spec['containers']:
        ct.pop('command',None)
    if not subset(obj,want):
        return False
    if job:
        if not any(c['type']=='Complete' and c['status']=='True' for c in obj.get('status',{}).get('conditions',[])):
            return False
        return 'complete' in k('-n','shop','logs','job/audit-run','-c','reader').splitlines()
    if not any(c['type']=='Ready' and c['status']=='True' for c in obj.get('status',{}).get('conditions',[])):
        return False
    if sid=='W18':
        return (not obj['spec']['containers'][0].get('envFrom') and
                k('-n','shop','exec','settings','--','cat','/etc/app/mode')=='prod')
    if obj['spec'].get('initContainers') or obj['spec'].get('restartPolicy','Always')!='Always':
        return False
    for ct in obj['spec']['containers']:
        mount=ct['volumeMounts'][0]
        if mount.get('subPath') or mount.get('subPathExpr') or (ct['name']=='writer' and mount.get('readOnly')):
            return False
    lines=k('-n','shop','exec','logger','-c','reader','--','tail','-n','5','/logs/app.log').splitlines()
    log=k('-n','shop','logs','logger','-c','reader','--tail=5').splitlines()
    restarts=next(st['restartCount'] for st in obj['status']['containerStatuses'] if st['name']=='writer')
    if not restarts:
        print('Wait for a writer restart in the same Pod before checking persistence.')
        return False
    return lines.count('tick')>=2 and lines[-1]=='tick' and 'tick' in log

def check(q,state):
    import advanced
    if q in advanced.IDS:return advanced.check(q,state)
    c=BANK[q]
    if c['mode']=='kind':
        import nodes
        return nodes.check(q,state)
    if c['mode']=='cluster':
        import workloads
        return workloads.check(q,state)
    if c['mode']=='gateway':
        import gateway
        return gateway.check(q,state)
    if c['mode']=='decision':
        f=HOME/(q+'.answer')
        if not f.is_file() or f.is_symlink() or f.stat().st_size>2048:return False
        return ' '.join(f.read_text().split()) in c['answers']
    if c['mode']=='fault':
        print(call('bash',str(HERE/'fault/verify.sh'),q,seconds=75))
        return True
    sid=primary(q)
    def obj(n,ns='shop'):return get(n,ns)
    def same(o):
        return state['original'][o['kind']+'/'+o['metadata']['name']]==[o['metadata']['uid'],o.get('spec',{}).get('clusterIP')]
    def template(n):return obj('deploy/'+n)['spec']['template']['spec']
    def con(n):return template(n)['containers'][0]
    def manifest(f):return e.document(Path(f).read_text())
    def ref(container,name):return next(x for x in container['env'] if x['name']==name)
    if q=='B7':
        n='cilium-drill'
        if get('ciliumnetworkpolicy/retired',n,True) or not subset(get('netpol/protect',n),c['setup'][-2]):return False
        for who in ('good','bad'):
            k('-n',n,'exec',who,'--','nslookup','api.cilium-drill.svc.cluster.local')
            resp=subprocess.run(['kubectl','-n',n,'exec',who,'--','wget','-T','3','-O-','http://api/health'],text=True,capture_output=True,timeout=10)
            if who=='good' and (resp.returncode or resp.stdout.strip()!='ok'):return False
            if who=='bad' and (not resp.returncode or not re.search('timed out|timeout|refused',resp.stderr,re.I)):return False
        return True
    if q=='B8':
        n='courier-lab'
        h=json.loads(call('helm','history','courier','-n',n,'-o','json'))
        d=get('deploy/courier',n)
        return len(h)==1 and int(h[0]['revision'])==1 and h[0]['chart'].startswith('agent-') and not get('cm/old-courier',n,True) and e.image_and_count(d,'1.29',2) and d['status'].get('availableReplicas',0)>=2
    if c.get('want'):
        for w in c['want']:
            m=w['metadata'];o=obj(w['kind'].lower()+'/'+m['name'],m['namespace'])
            if w['kind']=='Pod':
                spec=o['spec']
                spec['volumes']=[v for v in spec.get('volumes',[]) if not v['name'].startswith('kube-api-access-')]
                for ct in spec['containers']:
                    ct['volumeMounts']=[v for v in ct.get('volumeMounts',[]) if not v['name'].startswith('kube-api-access-')]
                spec['tolerations']=[v for v in spec.get('tolerations',[]) if v.get('key') not in ('node.kubernetes.io/not-ready','node.kubernetes.io/unreachable')]
            if sid in ('W7','W12','W18'):return live_workload(sid,o)
            if not subset(o,w):return False
            if w['kind']=='NetworkPolicy':
                spec=o['spec']
                if any(spec.get(d) and not w['spec'].get(d) for d in ('ingress','egress')):return False
            if sid=='N23' and o['kind']=='Service' and o['spec'].get('selector'):return False
            if sid=='N27' and m['name']=='books' and o['spec']['clusterIP']=='None':return False
        if sid=='m6':return con('web')['resources']['requests']['cpu']=='200m'
        if sid=='W10':return bool(obj('job/test-report')['spec']['template']['spec']['containers'])
        if sid=='W19':return obj('ns/restricted7',None)['metadata']['labels']['pod-security.kubernetes.io/enforce']=='restricted' and '3600' in o['spec']['containers'][0]['command']
        return True
    if sid in ('A4','A29','X6b'):
        user={'A4':'mira','A29':'system:serviceaccount:ui:reader','X6b':'lina'}[sid]
        def allowed(ns,verb,r,*extra):
            a=subprocess.run(['kubectl','-n',ns,'auth','can-i',verb,r,*extra,'--as='+user],capture_output=True,text=True,timeout=15)
            if a.stdout.strip() not in ('yes','no'):raise ValueError('Authorization check unavailable')
            return a.stdout.strip()=='yes'
        if sid=='X6b':return allowed('shop','get','configmap/banner') and not allowed('shop','get','configmap/other') and not allowed('shop','list','configmaps')
        return (allowed('shop','list','pods') and allowed('shop','get','pods','--subresource=log') and
                allowed('shop','get','pods')==(sid=='A4') and not allowed('shop','delete','pods') and
                not allowed('shop','get','secrets') and not allowed('data','list','pods'))
    if sid=='D10':
        pod=obj('pod/held')
        return same(pod) and pod['spec']['schedulingGates']==[{'name':'lab.example/capacity'}]
    if sid in ('D7','X24a'):
        n='front' if sid=='D7' else 'search'
        a=template(n)['affinity']['podAntiAffinity']
        return (not a.get('requiredDuringSchedulingIgnoredDuringExecution') and
            any(x['podAffinityTerm']['topologyKey']==e.HOST and x['podAffinityTerm']['labelSelector']['matchLabels']=={'app':n} for x in a['preferredDuringSchedulingIgnoredDuringExecution']) and
            (sid=='D7' or template(n)['nodeSelector']['disk']=='ssd') and con(n)['image']=='nginx:1.27')
    if sid=='F1':return (TMP/'api.names').read_text().splitlines()==['alpha','zulu']
    if sid=='F2':
        o=manifest(HOME/'web.yaml')
        return o['kind']=='Deployment' and o['metadata']['name']=='web' and o['metadata']['namespace']=='shop' and o['spec']['replicas']==2 and any(x['image']=='nginx:1.27' and x['ports'][0]['containerPort']==80 for x in o['spec']['template']['spec']['containers']) and not get('deploy/web','shop',True)
    if sid=='F5':
        a,b,h=[manifest(HOME/s) for s in ('api.yaml','svc.yaml','cpu.yaml')]
        return a['spec']['replicas']==obj('deploy/api')['spec']['replicas']==2 and a['metadata']['name']=='api' and b['metadata']['name']=='front-api' and b['spec']['ports'][0]['port']==80 and h['spec']['scaleTargetRef']['name']=='api' and h['spec']['maxReplicas']==8 and h['spec']['minReplicas']==2 and h['spec']['metrics'][0]['resource']['target']['averageUtilization']==65 and not get('hpa/api','shop',True) and not get('svc/front-api','shop',True)
    if sid in ('N2','F3','J6','X5a'):
        n,app,to={'N2':('api','api',8080),'F3':('front','web',80),'J6':('track','catalog','http'),'X5a':('api','api','http')}[sid]
        s=obj('svc/'+n,'trace-one' if sid=='J6' else 'shop');sp=s['spec']
        return same(s) and sp['selector']=={'app':app} and sp['ports'][0]['port']==80 and sp['ports'][0]['targetPort']==to
    if sid=='S3':
        pv=get('pv/db-old');claim=obj('pvc/db-storage','data')
        return same(pv) and pv['spec']['persistentVolumeReclaimPolicy']=='Retain' and claim['status']['phase']=='Bound' and claim['spec']['volumeName']=='db-old' and pv['spec']['claimRef']['uid']==claim['metadata']['uid']
    if sid=='W1':
        d=obj('deploy/web')['spec']
        return con('web')['image']=='nginx:1.28' and d['replicas']==2 and d['strategy']['rollingUpdate']=={'maxSurge':1,'maxUnavailable':0}
    if sid in ('W2','X21a'):
        x=con('checkout')
        if x.get('envFrom') or ref(x,'MODE')['valueFrom']['configMapKeyRef']!={'key':'MODE','name':'settings'}:return False
        if sid=='X21a':return len(x['env'])==1
        return obj('cm/settings')['data']['MODE']=='prod' and ref(x,'API_TOKEN')['valueFrom']['secretKeyRef']=={'name':'api-key','key':'API_TOKEN'} and base64.b64decode(obj('secret/api-key')['data']['API_TOKEN'])==b'demo-key-only'
    if sid=='W13':
        return {x['name']:x['resources']['requests']['cpu'] for x in template('web')['containers']}=={'nginx':'200m','observer':'50m'}
    if sid in ('X22a','W14','X22b'):
        live=sid=='X22b'
        o=obj('hpa/storefront') if live else manifest(TMP/'web-hpa.yaml' if sid=='X22a' else HOME/'final.yaml')
        s=o['spec'];m={r['resource']['name']:r['resource']['target'] for r in s['metrics']}
        if o['kind']!='HorizontalPodAutoscaler' or o['metadata']['namespace']!='shop' or s['scaleTargetRef']['name']!='web':return False
        if live:return same(o) and s['maxReplicas']==10 and m['cpu']['averageUtilization']==55 and m['memory']['averageUtilization']==70 and all(s['behavior'][z]['stabilizationWindowSeconds']==w for z,w in [('scaleUp',30),('scaleDown',300)])
        if get('hpa/web','shop',True):return False
        if sid=='X22a':return s['minReplicas']==3 and s['maxReplicas']==10 and m['cpu']['averageUtilization']==55
        return s['minReplicas']==2 and s['maxReplicas']==8 and m['cpu']['averageValue']=='250m' and m['memory']['averageUtilization']==70 and s['behavior']['scaleDown']['stabilizationWindowSeconds']==300

    if sid=='X16a':
        live=obj('svc/web-lb')
        return same(obj('svc/web')) and all(o['spec']['type']=='LoadBalancer' and o['spec']['selector']=={'app':'web'} and o['spec']['ports'][0]['port']==443 and o['spec']['ports'][0]['targetPort']==8443 for o in [live,manifest(HOME/'lb.yaml')])
    if sid=='X16b':
        s=obj('svc/catalog','tools')['spec']
        return s['type']=='ExternalName' and s['externalName']=='catalog.shop.svc.cluster.local' and not s.get('selector')
    if sid in ('X18a','X18b'):
        o=obj('ingress/store');s=o['spec'];r=s['rules'][0];p=r['http']['paths'][0]
        return same(o) and s['ingressClassName']=='public' and r['host']=='store.lab' and p['path']=='/api' and p['pathType']=='Prefix' and p['backend']['service']['name']=='api'
    if sid=='X19a':
        a=obj('ds/agent','ops')['spec']['template']['spec']
        return a['hostNetwork'] and a['dnsPolicy']=='ClusterFirstWithHostNet'
    if sid=='X20b':return not obj('deploy/web')['spec'].get('paused') and con('web')['image']=='nginx:1.28' and ref(con('web'),'MODE')['value']=='blue'
    if sid=='X23a':
        a=con('api');pr=a['startupProbe']
        original=c['setup'][0]['spec']['template']['spec']['containers'][0]
        if not subset(a,original):return False
        import workloads
        if not workloads.rolled('api',count=2):return False
        return pr['httpGet']['path']=='/started' and pr['httpGet']['port']==8080 and pr['periodSeconds']*pr['failureThreshold']==120 and 'livenessProbe' in a and 'readinessProbe' in a
    if sid=='m15':return ref(obj('deploy/probe-client','tools')['spec']['template']['spec']['containers'][0],'HEALTH_URL')['value']=='http://api.shop/health'
    if sid=='m16':
        saved=(TMP/'previous.log').read_text().strip()
        return bool(saved) and saved==k('-n','shop','logs','checkout','-c','app','--previous')
    if sid=='P2':
        from packaging_labs import argo_check
        return argo_check(state)
    if sid in ('P4','P5','P17','P18'):
        root=ROOT/'05'
        if any((root/'base'/x.name).read_bytes()!=x.read_bytes() for x in (HERE/'timed/05/base').glob('*.yaml')):return False
        west=sid in ('P17','P18')
        raw=k('kustomize',str(root/('west' if west else 'overlays/prod')))
        from packaging_labs import objects
        if sid!='P17':
            saved=(TMP/('blue.yaml' if west else 'prod.yaml')).read_text()
            if list(objects(saved))!=list(objects(raw)):return False
        objs={ob['kind']:ob for ob in (e.document(s) for s in re.split(r'(?m)^---\s*$',raw) if s.strip())}
        d=objs['Deployment'];c=d['spec']['template']['spec']['containers'][0]
        if west:
            cm=objs['ConfigMap']
            if not objs['Service']['spec']['selector']==d['spec']['selector']['matchLabels']=={'app':'web'}:return False
            if any(ob['metadata'].get('namespace')!='dev' for ob in objs.values()):return False
            return d['metadata']['namespace']=='dev' and d['metadata']['name']==objs['Service']['metadata']['name']=='west-web' and d['spec']['template']['metadata']['labels']['team']=='orders' and ref(c,'HOST')['value']=='west-web' and cm['data']['COLOR']=='blue' and c['envFrom'][0]['configMapRef']['name']==cm['metadata']['name'] and 'replacements:' in (root/'west/kustomization.yaml').read_text()
        ok=d['metadata']['namespace']=='prod' and d['spec']['replicas']==4 and c['image']=='nginx:1.28'
        if not ok or d['metadata']['name']!='web':return False
        if sid=='P4':return True
        cm=objs['ConfigMap']
        name=cm['metadata']['name']
        if cm['metadata']['namespace']!='prod' or cm['data']['MODE']!='prod' or c['resources']['requests']['cpu']!='200m':return False
        if not re.fullmatch('runtime-[a-z0-9]{10}',name):return False
        # An explicit entry overrides envFrom, even when it contains the wrong value.
        for entry in c.get('env',[]):
            if entry['name']=='MODE':
                source=entry.get('valueFrom',{}).get('configMapKeyRef',{})
                return source.get('key')=='MODE' and source.get('name')==name
        return any(x.get('configMapRef',{}).get('name')==name and not x.get('prefix') for x in c.get('envFrom',[]))
    if sid=='X11a':
        d=manifest(TMP/'metrics.yaml')
        return d['metadata']['name']=='metrics' and d['metadata']['namespace']=='ops' and e.image_and_count(d,'1.29',3) and not get('deploy/metrics','ops',True)
    if sid=='P13':
        d=ROOT/'release'
        rendered=call('helm','template','probe',str(d/'agent'),'-n','tools','-f',str(d/'lab.yaml'))
        return e.image_and_count(e.document(rendered),'1.27',2) and e.document(rendered)['metadata']['name']=='probe'
    if sid in ('P1','P8','P15','P16'):
        name,ns=('scout','tools') if sid in ('P1','P8') else ('pilot','ops')
        d=obj('deploy/'+name,ns)
        h=json.loads(call('helm','history',name,'-n',ns,'-o','json'))
        if h[-1]['status']!='deployed':return False
        if sid=='P1':return e.image_and_count(d,'1.27',2) and manifest(TMP/'agent.yaml')==e.document(call('helm','get','manifest',name,'-n',ns))
        if sid=='P8':return len(h)>=3 and e.image_and_count(d,'1.27',2) and 'nginx:1.28' in call('helm','get','manifest',name,'-n',ns,'--revision','2')
        return len(h)==2 and e.image_and_count(d,'1.29',2) and (sid=='P15' or (TMP/'pilot-image').read_text().strip()=='nginx:1.29')
    raise ValueError('Unknown check')

def grade(sel):
    if not STATE.is_file():sys.exit('Start this exercise first.')
    s=json.loads(STATE.read_text())
    ids=SETS.get(sel,[sel]) if sel else s['ids']
    if not set(ids)<=set(s['ids']):sys.exit('Not in this attempt.')
    if s['ns']:
        if k('config','current-context')!=s['context'] or get('ns/kube-system')['metadata']['uid']!=s['cluster']:sys.exit('Wrong cluster')
        for ns,uid in s['ns'].items():
            if get('ns/'+ns)['metadata']['uid']!=uid:sys.exit('Namespace replaced')
    score=0
    for q in ids:
        try:ok=check(q,s)
        except (KeyError,ValueError,TypeError,IndexError,StopIteration,RuntimeError,OSError,subprocess.TimeoutExpired) as err:
            ok=False
            print('Check the requested resource, field or file.',str(err).splitlines()[0][:120] if str(err) and q!='W2' else '')
        score+=bool(ok)
        print('PASS' if ok else 'CHECK',q,BANK[q]['mode'])
    if len(ids)==1:print('Worked answer: startexam help '+ids[0])
    print('%d/%d checks. Confirm full behavior independently.'%(score,len(ids)))
    return int(score!=len(ids))

def route(action,sel,yes):
    if sel in ('help','solution','tip'):
        sys.exit('Use startexam help ID or startexam tip ID.')
    previous=json.loads(STATE.read_text()) if STATE.is_file() else {}
    review=previous.get('review') or (sel in SETS and 5<=int(sel)<=52)
    if not review:practice.enrich(BANK)
    if action=='verify' and not sel and STATE.is_file():return grade(None)
    if sel=='list':
        for code,c in BANK.items():print(code,c['mode'],c['title'])
        return 0
    if sel=='inspect':inspect();return 0
    if sel=='sets':
        print('1–4 and 53–60: live mocks. 5–52: written checks. all: q1–q20.')
        for n,ids in SETS.items():print(n,' '.join(ids))
        return 0
    raw=(sel or '').lower()
    code=LOOKUP.get(raw,raw)
    if code in SETS or (code in BANK and BANK[code]['mode']!='mock'):
        if action=='verify':return grade(code)
        start(code,yes)
        return 0
    return None


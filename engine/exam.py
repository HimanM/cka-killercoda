#!/usr/bin/env python3
"""CKA mocks. Python 3.8+ and kubectl. Only use in a disposable playground."""
import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

HOME = Path.home()
ROOT = HOME / 'cka-mock'
TMP = Path('/tmp')
NS = ['place','repair','pathlab','release-lab']
TOPICS = ['Placement','Application repair','Service traffic','Release handoff']
HOST = 'kubernetes.io/hostname'
PROMPTS = [
'Find the node running Pod `cache` in namespace `place` and read its `kubernetes.io/hostname` label. Add a `nodeSelector` for that hostname to Deployment `index` in namespace `place`. Do not set `nodeName` or edit nodes.',
'Give Deployment `near` in namespace `place` required Pod affinity for `role=cache` in its own namespace using `matchLabels` and `kubernetes.io/hostname` topology. Do not hard-code a node.',
'Give Deployment `front` in namespace `place` a preferred Pod anti-affinity term of weight `100` against `app=front` in its own namespace using `kubernetes.io/hostname` topology. Retain `2` replicas and allow them to share one worker node.',
'Add an `Equal` toleration to Deployment `batch` in namespace `place` for taint `dedicated=batch:NoSchedule`. Do not create a taint.',
'Add a `kubernetes.io/hostname` topology spread constraint to Deployment `front` in namespace `place` with `maxSkew` `1`, `ScheduleAnyway`, and `matchLabels` `app=front`. Preserve the earlier anti-affinity when running the full set.',
'Repair Service `front` in namespace `repair` in place. Keep its original `clusterIP` and type `ClusterIP`, select only `app=web`, and forward TCP port `80` to numeric `targetPort` `80`. Test with a client Pod.',
'Change ConfigMap `mode` key `MODE` to `prod` in namespace `repair`. Inject only that key as `MODE` into container `nginx` of Deployment `web` via `configMapKeyRef`, with no literal values, and verify the new environment.',
'In namespace `repair`, create Role `observe` with one rule for `get` and `list` on core `pods` only. Bind it to ServiceAccount `audit` via RoleBinding `audit-read`, and confirm Pod listing is allowed and Secret reading is denied.',
'In namespace `repair`, create NetworkPolicy `web-in` for `app=web`. Permit ingress only from Pods with `role=client` in the same namespace on TCP port `80`. Use `matchLabels`, leave egress untouched, and test both allowed and denied client Pods.',
'In namespace `repair`, set CPU request `100m` and memory limit `128Mi` on container `nginx` of Deployment `web`. Retain the previous `MODE` reference when running the full set, and verify the rollout.',
'In namespace `pathlab`, preserve Service `entry` and its `clusterIP`. Change its selector to `app=echo` only and inspect the EndpointSlice; the numeric backend port is updated in a separate task.',
'In namespace `pathlab`, keep Service `entry` on TCP port `80` and set its numeric `targetPort` to `80`. Verify the endpoint port and inspect backend readiness.',
'In namespace `pathlab`, create ingress-only NetworkPolicy `echo-in` selecting `app=echo` and allowing only Pods with `role=probe` in the same namespace on TCP port `80`. Use `matchLabels` and preserve NetworkPolicy `isolate`.',
'In namespace `pathlab`, create egress-only NetworkPolicy `probe-out` for `role=probe` with one rule allowing `app=echo` in the same namespace on TCP port `80`. Keep NetworkPolicy `isolate`; DNS egress is configured in a separate task.',
'In NetworkPolicy `probe-out` in namespace `pathlab`, allow `role=probe` to reach only Pods labeled `k8s-app=kube-dns` in namespace `kube-system` on UDP and TCP port `53`. Use `matchLabels` in one combined peer, keep the `app=echo` TCP port `80` rule, and verify `probe` and `outsider`.',
'Install `./agent` as Helm release `beacon` using `lab.yaml` in namespace `release-lab`. Override `image.tag` as the string `1.28`. Confirm `2` replicas and image `nginx:1.28`, and do not uninstall between tasks.',
'Upgrade Helm release `beacon` in namespace `release-lab` to image `nginx:1.29` using `./agent`. Retain `2` replicas without passing `lab.yaml` again, and confirm release revision `2` is deployed.',
'Save the Helm manifest output from release `beacon` revision `2` in namespace `release-lab` as `drill/base/app.yaml`. Add `drill/base/kustomization.yaml` referencing only `app.yaml`, preserving original content apart from whitespace and comments.',
'Create Kustomize overlay `drill/audit` using `../base`. Set namespace `audit`, name prefix `audit-`, and `3` replicas, and render to `/tmp/audit.yaml`. Keep image `nginx:1.29`, and do not create namespace `audit` or modify the live release.',
'Save an `autoscaling/v2` HorizontalPodAutoscaler for Deployment `beacon` in namespace `release-lab` as `/tmp/beacon-hpa.yaml`. Name it `beacon`, use `2` to `7` replicas, `65%` average CPU utilization, and scale-down stabilization `120` seconds. Validate without installing, and explain the missing CPU request.',
]
CHART = {'agent/Chart.yaml': 'apiVersion: v2\nname: agent\nversion: 0.1.0\nappVersion: "1.27"\n',
 'agent/templates/deploy.yaml': 'apiVersion: apps/v1\n'
                                'kind: Deployment\n'
                                'metadata:\n'
                                '  name: {{ .Release.Name }}\n'
                                '  namespace: {{ .Release.Namespace }}\n'
                                'spec:\n'
                                '  replicas: {{ .Values.replicas }}\n'
                                '  selector:\n'
                                '    matchLabels:\n'
                                '      app: {{ .Release.Name }}\n'
                                '  template:\n'
                                '    metadata:\n'
                                '      labels:\n'
                                '        app: {{ .Release.Name }}\n'
                                '    spec:\n'
                                '      containers:\n'
                                '        - name: app\n'
                                '          image: "{{ .Values.image.repository }}:{{ .Values.image.tag }}"\n'
                                '          ports:\n'
                                '            - containerPort: 80\n',
 'agent/values.yaml': 'replicas: 1\nimage:\n  repository: nginx\n  tag: "1.27"\n',
 'lab.yaml': 'replicas: 2\n'}

def call(*args, data=None, seconds=35):
    cp = subprocess.run(args,input=data,text=True,capture_output=True,timeout=seconds)
    if cp.returncode:
        raise RuntimeError((cp.stderr or cp.stdout or 'command failed').strip()[:350])
    return cp.stdout.strip()

def k(*args, data=None):
    return call('kubectl','--request-timeout=20s',*args,data=data)

def get(name,ns=None,optional=False):
    args = ['-n',ns] if ns else []
    args += ['get',name,'-o','json']
    if optional:
        args.append('--ignore-not-found')
    return json.loads(k(*args) or '{}')

def group(q):
    return (q-1)//5

def numbers(sel):
    if sel=='all':
        return list(range(1,21))
    if sel in ['q'+str(i) for i in range(1,21)]:
        return [int(sel[1:])]
    if sel in ['1','2','3','4']:
        return list(range(5*int(sel)-4,5*int(sel)+1))
    sys.exit('Use a set 1–4, q1–q20 or all.')

def save(path,text):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('x',encoding='utf-8') as f:
        f.write(text)

def question(i):
    n=group(i)
    launch = ('Fresh playground after installation: startexam cka-mock q%d\n'
              'Full set instead: startexam cka-mock %d\n'
              'Read: cat ~/q%d.txt\n' % (i,n+1,i))
    return launch+('\nQ%d   |   Set %d   |   %s\nNamespace: %s\n\n%s\n\n%s\n\nVerify: verifyexam cka-mock q%d\n'
        %(i,n+1,TOPICS[n],NS[n],PROMPTS[i-1],[
            'Use Deployment Pod templates. Wait for cache to be scheduled before Q1. Do not change nodes.',
            'Keep the original web Deployment and clients. Verify the intended behavior in addition to the object.',
            'Keep both clients and isolate. The DNS exercise assumes the standard kube-dns labels and a policy-capable cluster.',
            'Work from ~/cka-mock/release. Use the starter chart there. Use a fresh lab for a new attempt.'
        ][n],i))

def helm(*args):
    return call('helm',*args,'-n',NS[3],seconds=75)

def set_up(g,only):
    ns=NS[g]
    def cmd(*args):
        return k('-n',ns,*args)
    def obj(kind,name,spec):
        payload={'apiVersion':'networking.k8s.io/v1','kind':kind,'metadata':{'name':name,'namespace':ns},'spec':spec}
        return k('create','-f','-',data=json.dumps(payload))
    def client(name,label):
        cmd('run',name,'--image=busybox:1.36','--labels=role='+label,'--restart=Never','--','sleep','10800')
    if g==0:
        cmd('run','cache','--image=nginx:1.27','--labels=role=cache')
        for name in ['index','near','front','batch']:
            cmd('create','deploy',name,'--image=nginx:1.27','--replicas='+('2' if name=='front' else '1'))
    elif g==1:
        cmd('create','deploy','web','--image=nginx:1.27')
        cmd('create','service','clusterip','front','--tcp=80:8081')
        cmd('create','cm','mode','--from-literal=MODE=dev')
        cmd('create','sa','audit')
        client('good','client')
        client('bad','other')
        if only==9:
            cmd('patch','svc','front','--type=merge','-p',json.dumps({'spec':{'selector':{'app':'web'},'ports':[{'port':80,'targetPort':80}]}}))
    elif g==2:
        cmd('create','deploy','echo','--image=nginx:1.27','--port=80')
        cmd('create','service','clusterip','entry','--tcp=80:8081')
        client('probe','probe')
        client('outsider','other')
        scope={'podSelector':{'matchLabels':{'role':'probe'}},'policyTypes':['Egress']}
        obj('NetworkPolicy','isolate',scope)
        if only in [12,13,14,15]:
            cmd('patch','svc','entry','--type=merge','-p',json.dumps({'spec':{'selector':{'app':'echo'},'ports':[{'port':80,'targetPort':8081 if only==12 else 80}]}}))
        if only==15:
            obj('NetworkPolicy','probe-out',dict(scope,egress=[{'to':[{'podSelector':{'matchLabels':{'app':'echo'}}}],'ports':[{'port':80,'protocol':'TCP'}]}]))
            obj('NetworkPolicy','echo-in',{'podSelector':{'matchLabels':{'app':'echo'}},'policyTypes':['Ingress'],'ingress':[{'from':[{'podSelector':scope['podSelector']}],'ports':[{'port':80,'protocol':'TCP'}]}]})
    else:
        for path,content in CHART.items():
            save(ROOT/'release'/path,content)
        path=ROOT/'release'
        if only in [17,18,19,20]:
            helm('install','beacon',str(path/'agent'),'-f',str(path/'lab.yaml'),'--set-string','image.tag=1.28')
        if only in [18,19]:
            helm('upgrade','beacon',str(path/'agent'),'--reuse-values','--set-string','image.tag=1.29')
        if only==19:
            save(path/'drill/base/app.yaml',helm('get','manifest','beacon','--revision','2')+'\n')
            save(path/'drill/base/kustomization.yaml','apiVersion: kustomize.config.k8s.io/v1beta1\nkind: Kustomization\nresources:\n  - app.yaml\n')

def has_helm():
    import shutil
    return bool(shutil.which('helm'))

def ensure_helm():
    if has_helm():
        call('helm','version','--short')
        return
    import hashlib,io,platform,tarfile,urllib.request
    if platform.system()!='Linux' or platform.machine() not in ('x86_64','amd64'):
        sys.exit('Install Helm 3.19+ or 4 on this host first.')
    dest=(Path('/usr/local/bin') if os.geteuid()==0 else HOME/'.local/bin')/'helm'
    if str(dest.parent) not in os.get_exec_path():
        sys.exit('Add '+str(dest.parent)+' to PATH and try again.')
    dest.parent.mkdir(exist_ok=True,parents=True)
    url='https://get.helm.sh/helm-v4.0.5-linux-amd64.tar.gz'
    checksum='730e4e9fbff94168249ddd0b9b1b8c357b7f64815462dd88c6b39f09bf18b814'
    print('Downloading',url)
    with urllib.request.urlopen(url,timeout=40) as response:
        data=response.read(80*1024**2)
    if hashlib.sha256(data).hexdigest()!=checksum:
        sys.exit('Helm archive checksum mismatch. Stopped.')
    with tarfile.open(fileobj=io.BytesIO(data),mode='r:gz') as archive:
        member=archive.getmember('linux-amd64/helm')
        if not member.isfile():
            sys.exit('Expected regular Helm binary.')
        with dest.open('xb') as out:
            out.write(archive.extractfile(member).read())
    dest.chmod(0o755)
    print(call(str(dest),'version','--short'))



def start(sel,yes):
    qs=numbers(sel)
    gs=sorted(set(group(i) for i in qs))
    cluster=get('ns/kube-system')['metadata']['uid']
    context=k('config','current-context')
    if (ROOT/'attempt.json').is_file() and not ROOT.is_symlink():
        state=json.loads((ROOT/'attempt.json').read_text())
        if (state['cluster']==cluster and state['context']==context and set(qs)<=set(state['questions']) and
                all(get('ns/'+NS[g])['metadata']['uid']==state['namespaces'][NS[g]] for g in gs)):
            print('Resuming. No cluster resources or files have been changed.')
            for q in qs:
                print(question(q))
            return
    print('Context:',context,'  Create only:',', '.join(NS[i] for i in gs))
    if ROOT.exists() or ROOT.is_symlink():
        sys.exit('Existing ~/cka-mock left untouched. Reopen the saved questions or use a fresh playground.')
    for path in [HOME/('q%d.txt'%i) for i in qs]+[HOME/'cka-questions.txt']:
        if path.exists() or path.is_symlink():
            sys.exit('Refusing to overwrite '+str(path))
    for g in gs:
        if get('ns/'+NS[g],optional=True):
            sys.exit('Namespace already exists: '+NS[g]+'. Use a fresh playground.')
    if 3 in gs:
        if not has_helm():
            print('Helm missing. Setup will download and checksum Helm 4.0.5 for Linux amd64.')
        if 19 in qs and get('ns/audit',optional=True):
            sys.exit('Namespace audit already exists. Use a fresh playground for q19.')
        for path in [TMP/f for n,f in [(19,'audit.yaml'),(20,'beacon-hpa.yaml')] if n in qs]:
            if path.exists() or path.is_symlink():
                sys.exit('Existing exam file: '+str(path)+'. Use a fresh playground.')
    if not yes and input('Disposable playground only. Type START to continue: ')!='START':
        sys.exit('Cancelled. No changes made.')
    if get('ns/kube-system')['metadata']['uid']!=cluster or k('config','current-context')!=context:
        sys.exit('Cluster or context changed. Aborting.')
    if 3 in gs:
        ensure_helm()
    ROOT.mkdir(mode=0o700)
    state={'cluster':cluster,'context':context,'questions':qs,'namespaces':{},'services':{}}
    for g in gs:
        ns=NS[g]
        created=json.loads(k('create','ns',ns,'-o','json'))
        state['namespaces'][ns]=created['metadata']['uid']
        for attempt in range(30):
            if get('sa/default',ns,True):
                break
            time.sleep(1)
        else:
            raise RuntimeError('No default ServiceAccount in '+ns)
        set_up(g,qs[0] if len(qs)==1 else None)
        if g in (1,2):
            s=get('svc/'+('front' if g==1 else 'entry'),ns)
            state['services'][ns]=[s['metadata']['uid'],s['spec']['clusterIP']]
    import inputs
    for i in qs:
        inputs.validate('q%d'%i, 'mock', HOME, len(qs) == 1)
        save(HOME/('q%d.txt'%i),question(i))
    save(HOME/'cka-questions.txt','\n'.join(question(i) for i in qs))
    save(ROOT/'attempt.json',json.dumps(state,indent=2))
    print('Read ~/cka-questions.txt or ~/q%d.txt. Wait for initial Pods to become Ready.'%qs[0])
    if 3 in gs:
        print('For release tasks: cd ~/cka-mock/release')
    print('Grade with: verifyexam cka-mock '+sel)


def same_service(state,ns,svc):
    return (state['services'][ns]==[svc['metadata']['uid'],svc['spec']['clusterIP']]
            and svc['spec']['type']=='ClusterIP')

def ports(rule):
    return sorted((v.get('protocol','TCP'),v.get('port'),v.get('endPort')) for v in rule['ports'])

def ingress(ns,name,app,role):
    s=get('netpol/'+name,ns)['spec']
    return (s['podSelector']=={'matchLabels':{'app':app}} and s['policyTypes']==['Ingress']
            and len(s['ingress'])==1 and s['ingress'][0]['from']==[{'podSelector':{'matchLabels':{'role':role}}}]
            and ports(s['ingress'][0])==[('TCP',80,None)])

def document(source):
    # Client-only conversion avoids applying a candidate manifest.
    data=k('create','--validate=false','--dry-run=client','-f','-','-o','json',data=source)
    return json.loads(data)

def image_and_count(obj,tag,n):
    c=obj['spec']['template']['spec']['containers']
    return (obj['kind']=='Deployment' and obj['spec']['replicas']==n and
            any(x['name']=='app' and x['image']=='nginx:'+tag for x in c))

def check(i,state):
    ns=NS[group(i)]
    def resource(name):
        return get(name,ns)
    def template(name):
        return resource('deploy/'+name)['spec']['template']['spec']
    def app():
        return next(x for x in template('web')['containers'] if x['name']=='nginx')
    def matches(t,labels):
        return (t.get('topologyKey')==HOST and t.get('labelSelector')=={'matchLabels':labels}
                and t.get('namespaces',[ns])==[ns] and not any(z in t for z in ('namespaceSelector','matchLabelKeys','mismatchLabelKeys')))
    if i==1:
        node=resource('pod/cache')['spec']['nodeName']
        pod=template('index')
        return not pod.get('nodeName') and pod['nodeSelector'][HOST]==get('node/'+node)['metadata']['labels'][HOST]
    if i==2:
        pod=template('near')
        return (not pod.get('nodeName') and HOST not in pod.get('nodeSelector',{})
                and any(matches(v,{'role':'cache'}) for v in pod['affinity']['podAffinity']['requiredDuringSchedulingIgnoredDuringExecution']))
    if i==3:
        a=template('front')['affinity']['podAntiAffinity']
        return (not a.get('requiredDuringSchedulingIgnoredDuringExecution') and resource('deploy/front')['spec']['replicas']==2
                and any(v['weight']==100 and matches(v['podAffinityTerm'],{'app':'front'}) for v in a['preferredDuringSchedulingIgnoredDuringExecution']))
    if i==4:
        return any(t.get('key')=='dedicated' and t.get('operator','Equal')=='Equal' and t.get('value')=='batch' and t.get('effect')=='NoSchedule' for t in template('batch')['tolerations'])
    if i==5:
        return any(t['maxSkew']==1 and t['topologyKey']==HOST and t['whenUnsatisfiable']=='ScheduleAnyway' and t['labelSelector']=={'matchLabels':{'app':'front'}} for t in template('front')['topologySpreadConstraints'])
    if i in [6,11,12]:
        obj=resource('svc/'+('front' if i==6 else 'entry'))
        spec=obj['spec']
        selector=spec.get('selector')=={'app':'web' if i==6 else 'echo'}
        port=len(spec['ports'])==1 and any(p['port']==80 and p['protocol']=='TCP' and p['targetPort']==80 for p in spec['ports'])
        return same_service(state,ns,obj) and (selector if i==11 else port if i==12 else selector and port)
    if i==7:
        c=app()
        return (resource('cm/mode')['data']['MODE']=='prod' and not c.get('envFrom')
                and any(e['name']=='MODE' and e.get('valueFrom',{}).get('configMapKeyRef',{}).get('name')=='mode'
                        and e['valueFrom']['configMapKeyRef']['key']=='MODE' for e in c['env']))
    if i==8:
        rules=resource('role/observe')['rules']
        b=resource('rolebinding/audit-read')
        return (len(rules)==1 and rules[0]['apiGroups']==[''] and rules[0]['resources']==['pods']
                and sorted(rules[0]['verbs'])==['get','list'] and not rules[0].get('resourceNames')
                and b['roleRef']['kind']=='Role' and b['roleRef']['name']=='observe' and len(b['subjects'])==1
                and b['subjects'][0]['kind']=='ServiceAccount' and b['subjects'][0]['name']=='audit'
                and b['subjects'][0].get('namespace',ns)==ns)
    if i in (9,13):
        return ingress(ns,'web-in','web','client') if i==9 else ingress(ns,'echo-in','echo','probe')
    if i==10:
        r=app()['resources']
        return r['requests']['cpu']=='100m' and r['limits']['memory']=='128Mi'
    if i in (14,15):
        s=resource('netpol/probe-out')['spec']
        iso=resource('netpol/isolate')['spec']
        if (s['podSelector']!={'matchLabels':{'role':'probe'}} or s['policyTypes']!=['Egress']
                or iso['podSelector']!=s['podSelector'] or iso['policyTypes']!=['Egress'] or iso.get('egress')):
            return False
        app_peer={'podSelector':{'matchLabels':{'app':'echo'}}}
        dns_peer={'namespaceSelector':{'matchLabels':{'kubernetes.io/metadata.name':'kube-system'}},
                  'podSelector':{'matchLabels':{'k8s-app':'kube-dns'}}}
        web=any(r.get('to')==[app_peer] and ports(r)==[('TCP',80,None)] for r in s['egress'])
        dns=any(r.get('to')==[dns_peer] and ports(r)==[('TCP',53,None),('UDP',53,None)] for r in s['egress'])
        return (web and len(s['egress'])==1 and i==14) or (web and dns and len(s['egress'])==2)
    base=ROOT/'release/drill/base'
    if i==16:
        v=json.loads(helm('get','values','beacon','--revision','1','-o','json'))
        return (v['replicas']==2 and v['image']['tag']=='1.28' and
                image_and_count(document(helm('get','manifest','beacon','--revision','1')),'1.28',2))
    if i==17:
        revs=json.loads(helm('history','beacon','-o','json'))
        return int(revs[-1]['revision'])==2 and revs[-1]['status']=='deployed' and image_and_count(resource('deploy/beacon'),'1.29',2)
    if i==18:
        expected=document(helm('get','manifest','beacon','--revision','2'))
        return (document((base/'app.yaml').read_text())==expected and
                document(k('kustomize',str(base)))==expected and (base/'kustomization.yaml').is_file())
    if i==19:
        if get('ns/audit',optional=True):
            return False
        actual=document((TMP/'audit.yaml').read_text())
        return (actual==document(k('kustomize',str(base.parent/'audit'))) and
                actual['metadata']['name']=='audit-beacon' and actual['metadata']['namespace']=='audit'
                and image_and_count(actual,'1.29',3) and image_and_count(resource('deploy/beacon'),'1.29',2)
                and not get('deploy/audit-beacon','audit',True) and check(18,state))
    if i==20:
        raw=(TMP/'beacon-hpa.yaml').read_text()
        obj=document(raw)
        s=obj['spec']
        m=s['metrics']
        if not (obj['kind']=='HorizontalPodAutoscaler' and obj['apiVersion']=='autoscaling/v2' and
                obj['metadata']['name']=='beacon' and obj['metadata']['namespace']==ns and
                s['minReplicas']==2 and s['maxReplicas']==7 and s['scaleTargetRef']=={'apiVersion':'apps/v1','kind':'Deployment','name':'beacon'} and
                len(m)==1 and m[0]['type']=='Resource' and m[0]['resource']['name']=='cpu' and
                m[0]['resource']['target']=={'type':'Utilization','averageUtilization':65} and
                s['behavior']['scaleDown']['stabilizationWindowSeconds']==120):
            return False
        k('-n',ns,'apply','--dry-run=server','--validate=strict','-f','-',data=raw)
        return not get('hpa/beacon',ns,True)
    return False

def verify(sel):
    if not (ROOT/'attempt.json').is_file():
        sys.exit('Start a graded question or set first. Timed m cases use the manual rubric.')
    state=json.loads((ROOT/'attempt.json').read_text())
    qs=numbers(sel) if sel else state['questions']
    if not set(qs)<=set(state['questions']):
        sys.exit('Requested questions were not initialized. Use verifyexam cka-mock for this attempt.')
    if state['context']!=k('config','current-context') or get('ns/kube-system')['metadata']['uid']!=state['cluster']:
        sys.exit('Wrong cluster or context. Return to the original playground.')
    for n in set(group(i) for i in qs):
        ns=NS[n]
        if get('ns/'+ns)['metadata']['uid']!=state['namespaces'][ns]:
            sys.exit('The original namespace was replaced: '+ns)
    score=0
    for i in qs:
        reason=''
        try:
            ok=check(i,state)
        except (KeyError,TypeError,ValueError,IndexError,StopIteration,RuntimeError,OSError,subprocess.TimeoutExpired) as exc:
            ok=False
            reason='  '+str(exc).split('\n')[0][:110]
        print(('PASS' if ok else 'CHECK')+'  q%d   %s%s'%(i,PROMPTS[i-1].split('. ')[0],reason))
        score+=int(ok)
    print('%d/%d object and file checks. Verify actual scheduling, rollouts, DNS, policy behavior and application traffic separately.'%(score,len(qs)))
    return 0 if score==len(qs) else 1

SOURCE = Path(__file__).resolve().parent

def install():
    target=Path('/usr/local/bin') if os.geteuid()==0 else HOME/'.local/bin'
    target.mkdir(exist_ok=True,parents=True)
    files=[target/n for n in ('startexam','starexam','verifyexam')]
    marker='SOURCE = Path('+repr(str(SOURCE))+')'
    for f in files:
        if f.exists() or f.is_symlink():
            if f.is_symlink() or marker not in f.read_text(errors='ignore'):
                sys.exit('Existing command found. No files changed. Use python3 exam.py start cka-mock 1 directly.')
    for path in files:
        src=Path(__file__).read_text()
        src=src.replace('SOURCE = Path(__file__).resolve().parent', marker,1)
        path.write_bytes(src.encode())
        path.chmod(0o755)
    print('Installed startexam, starexam and verifyexam in',target)
    if str(target) not in os.environ.get('PATH','').split(':'):
        print('Add that directory to PATH or use its absolute path.')

def main():
    args=sys.argv[1:]
    invoked=Path(sys.argv[0]).name
    if invoked in ('startexam','starexam','verifyexam'):
        args.insert(0,'verify' if invoked=='verifyexam' else 'start')
    if len(args)==3 and args[0]=='start' and args[1] in ('help','solution','tip'):
        sys.path.insert(0,str(SOURCE))
        import labs
        code=labs.LOOKUP.get(args[2].lower())
        if not code:sys.exit('Unknown ID. Use startexam list.')
        review=labs.STATE.is_file() and json.loads(labs.STATE.read_text()).get('review')
        answers=json.loads((SOURCE/'answers/help.json').read_text())
        import navigation
        if args[1]!='tip':print(navigation.guidance(code))
        print(answers[('review/' if review and 'review/'+code in answers else '')+code]['tip' if args[1]=='tip' else 'solution'])
        if args[1]!='tip' and not review and navigation.inspection(code):
            print(navigation.inspection(code))
        return 0
    if args==['install']:
        install()
        return 0
    if args and args[0] in ('start','verify') and args[1:2]!=['cka-mock']:
        args.insert(1,'cka-mock')
    parser=argparse.ArgumentParser(description='Disposable CKA playground practice')
    parser.add_argument('action',choices=['start','verify'])
    parser.add_argument('course',choices=['cka-mock'])
    parser.add_argument('selection',nargs='?',help='PDF ID, set number, all, list, sets or inspect')
    parser.add_argument('--yes',action='store_true',help='Confirm a disposable cluster without the START prompt')
    opt=parser.parse_args(args)
    sys.path.insert(0,str(SOURCE))
    import labs
    result=labs.route(opt.action,opt.selection,opt.yes)
    if result is not None:return result
    if opt.selection:opt.selection=opt.selection.lower()
    if opt.action=='verify':
        return verify(opt.selection)
    start(opt.selection or '1',opt.yes)
    return 0

if __name__=='__main__':
    try:
        sys.exit(main())
    except (OSError,ValueError,RuntimeError,subprocess.TimeoutExpired,EOFError) as exc:
        sys.exit('Stopped: '+str(exc)+'\nInspect the error. No automatic cleanup or resets. Use a fresh lab after incomplete setup.')

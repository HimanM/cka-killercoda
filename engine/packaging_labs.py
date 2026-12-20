"""Course exercises for isolated Helm releases and self-contained Kustomize trees."""
import json, hashlib, re, shutil, subprocess
from pathlib import Path
from exam import CHART, ROOT, TMP, get, call, k, save, image_and_count, ensure_helm, document
from workloads import ns_init, require
FIX=Path(__file__).resolve().parent/'fixtures/packaging'
LABS=('P3','P11','P19','P20','P21','P22','P23')
def objects(raw):
    # kubectl create -o json prints consecutive documents for a multi-object stream.
    stream=k('create','--dry-run=client','--validate=false','-f','-','-o','json',data=raw)
    decoder=json.JSONDecoder()
    while stream:
        obj,end=decoder.raw_decode(stream)
        yield obj
        stream=stream[end:].lstrip()
def identities(raw):
    return sorted((o['apiVersion'],o['kind'],o['metadata'].get('namespace',''),o['metadata']['name']) for o in objects(raw))
def argo_prepare(s):
    name='argo-cd-10.20.12'
    chart=ROOT/(name+'.tgz')
    call('curl','-fLsS','--retry','2','https://github.com/argoproj/argo-helm/releases/download/'+name+'/'+name+'.tgz','-o',str(chart),seconds=120)
    require(hashlib.sha256(chart.read_bytes()).hexdigest()=='f97db3ace770f5e137a21fe0faaa4b5b849276991c4062c1e88ace8b6c147d22','Chart digest mismatch')
    raw=call('helm','template','fleet',str(chart),'-n','ops','--kube-version','1.37.0','--set','crds.install=false')
    s['argo']=[list(x) for x in identities(raw)]
    require(len(s['argo'])==55,'Unexpected chart inventory')
    s['releases']=call('helm','list','-n','ops','-o','json')
def argo_check(s):
    raw=(TMP/'fleet.yaml').read_text()
    if 'argo-cd-10.20.12' not in raw:return False
    ids=[list(x) for x in identities(raw)]
    if 'argo' in s:
        return ids==s['argo'] and call('helm','list','-n','ops','-o','json')==s['releases']
    return len(ids)==55 and not any(o[1]=='CustomResourceDefinition' for o in ids)
def helm_history(name,ns):
    return json.loads(call('helm','history',name,'-n',ns,'-o','json'))
def release(q,s):
    ensure_helm()
    d=ROOT/'release'
    for f,txt in CHART.items():save(d/f,txt)
    if q=='P3':
        ns_init(s,'tools','dev')
        call('helm','install','scout',str(d/'agent'),'-n','dev')
        for i,tag in enumerate(['1.26','1.27','1.28','cka-missing']):
            call('helm','upgrade' if i else 'install','scout',str(d/'agent'),'-n','tools','-f',str(d/'lab.yaml'),'--set-string','image.tag='+tag)
        s['other']=get('deploy/scout','dev')['metadata']['uid']
        s['uid']=get('deploy/scout','tools')['metadata']['uid']
        require(image_and_count(get('deploy/scout','tools'),'cka-missing',2),'Bad image not staged')
        return
    ns_init(s,'flight')
    for f,txt in CHART.items():
        if f.startswith('agent/'):save(d/f.replace('agent/','bad/'),txt.replace('app: {{ .Release.Name }}','app: changed'))
    call('helm','install','pilot',str(d/'agent'),'-n','flight','-f',str(d/'lab.yaml'),'--set-string','image.tag=1.28')
    s['uid']=get('deploy/pilot','flight')['metadata']['uid']
    if q=='P21':
        try:call('helm','upgrade','pilot',str(d/'bad'),'-n','flight','--reuse-values','--set-string','image.tag=1.29')
        except RuntimeError:pass
        require(failed_selector(helm_history('pilot','flight')),'Expected a failed selector upgrade')
def failed_selector(hist):
    return any(h['status']=='failed' and 'selector' in h['description'].lower() and 'immutable' in h['description'].lower() for h in hist)
def release_check(q,s):
    if q=='P3':
        d=get('deploy/scout','tools')
        h=helm_history('scout','tools')
        return (d['metadata']['uid']==s['uid'] and h[-1]['status']=='deployed' and h[-1]['description'].lower().startswith('rollback to 3')
                and image_and_count(d,'1.28',2) and get('deploy/scout','dev')['metadata']['uid']==s['other']
                and image_and_count(get('deploy/scout','dev'),'1.27',1) and len(helm_history('scout','dev'))==1)
    d=get('deploy/pilot','flight')
    h=helm_history('pilot','flight')
    if d['metadata']['uid']!=s['uid'] or d['spec']['selector']['matchLabels']!={'app':'pilot'} or not failed_selector(h):return False
    if q=='P20':
        return (h[-1]['status']=='failed' and image_and_count(d,'1.28',2) and
                image_and_count(document(call('helm','get','manifest','pilot','-n','flight','--revision',str(h[-1]['revision']))),'1.29',2))
    return (any(row['description'].lower().startswith('rollback to 1') for row in h[2:-1]) and h[-1]['status']=='deployed'
            and image_and_count(d,'1.29',2) and image_and_count(document(call('helm','get','manifest','pilot','-n','flight')),'1.29',2))
def setup(q,s):
    if q in ('P3','P20','P21'):return release(q,s)
    ns_init(s,'prod' if q in ('P11','P22') else 'dev')
    tree=ROOT/'05'
    shutil.copytree(FIX/'base',tree/'base')
    if q=='P23':return
    sub={'P19':'west','P11':'overlays/prod','P22':'overlays/miss'}[q]
    overlay=tree/sub
    shutil.copytree(FIX/sub,overlay)
    if q=='P19':
        k('apply','-k',str(overlay))
        d=get('deploy/west-web','dev')
        s['uid']=d['metadata']['uid']
        s['old']=d['spec']['template']['spec']['containers'][0]['envFrom'][0]['configMapRef']['name']
        f=overlay/'kustomization.yaml'
        f.write_text(f.read_text().replace('COLOR=blue','COLOR=green').replace('includeSelectors: false','includeSelectors: true'))
        try:k('apply','--dry-run=server','-k',str(overlay))
        except RuntimeError as err:
            if 'immutable' in str(err).lower():return
            raise
        raise RuntimeError('Expected selector rejection')
def check(q,s):
    if q in ('P3','P20','P21'):return release_check(q,s)
    tree=ROOT/'05'
    if any((tree/'base'/p.name).read_bytes()!=p.read_bytes() for p in (FIX/'base').glob('*.yaml')):return False
    sub={'P19':'west','P11':'overlays/prod','P22':'overlays/miss','P23':'vault'}[q]
    raw=k('kustomize',str(tree/sub))
    items=list(objects(raw))
    objs={o['kind']:o for o in items}
    if len(items)!=len(objs):return False
    d=objs['Deployment'];template=d['spec']['template']
    c=next(c for c in template['spec']['containers'] if c['name']=='nginx')
    if q in ('P11','P22'):
        f=TMP/('final.yaml' if q=='P11' else 'after.yaml')
        return (list(objects(f.read_text()))==items and c['resources']['limits']['memory']=='256Mi' and c['resources']['requests']['cpu']=='200m'
                and d['metadata']['namespace']=='prod' and d['spec']['replicas']==4 and c['image']=='nginx:1.28'
                and objs['ConfigMap']['data']['MODE']=='prod' and c['envFrom'][0]['configMapRef']['name']==objs['ConfigMap']['metadata']['name'])
    if d['metadata']['namespace']!='dev':return False
    if q=='P23':
        ref=next(e for e in c['env'] if e['name']=='DB_PASSWORD')['valueFrom']['secretKeyRef']
        sec=objs['Secret'];name=sec['metadata']['name']
        return (d['metadata']['name']=='demo-web' and sec['metadata']['namespace']=='dev' and re.fullmatch('demo-login-[a-z0-9]{10}',name) is not None
                and ref['name']==name and ref['key']=='password' and sec['data']['password']=='bGFiLW9ubHk='
                and 'secretGenerator:' in (tree/'vault/kustomization.yaml').read_text())
    live=get('deploy/west-web','dev')
    name=c['envFrom'][0]['configMapRef']['name']
    actual=live['spec']['template']
    return (live['metadata']['uid']==s['uid'] and name!=s['old'] and name==objs['ConfigMap']['metadata']['name']
            and actual['spec']['containers'][0]['envFrom'][0]['configMapRef']['name']==name
            and actual['metadata']['labels']['team']=='orders' and objs['ConfigMap']['data']['COLOR']==get('cm/'+name,'dev')['data']['COLOR']=='green'
            and live['spec']['selector']['matchLabels']==d['spec']['selector']['matchLabels']==get('svc/west-web','dev')['spec']['selector']==objs['Service']['spec']['selector']=={'app':'web'})

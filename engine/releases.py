"""One fault chain or release task per clean studio namespace."""
import base64
from field import (NS, NG, BUSY, k, get, create, put, keep, stored, fetch, uid, pods,
                   deploy, container, resource, pod, ready, server, service, logs, run,
                   until, rolled, seen, save, answer, HOME, wait_for_dns)


def ref(name,kind,source,key):
    return dict(name=name,valueFrom={kind+'KeyRef':dict(name=source,key=key)})


def set_image(name,image):
    k('-n',NS,'set','image','deployment/'+name,'app='+image)
    until(lambda:rolled(name,NS),'completed revision '+image,240)


def setup(q,s):
    secret='db-'+s['token']
    if q in ('W27','W31'):
        env=[dict(name='DB_HOST',value='db.studio'),dict(name='DB_PASS',value=secret)]
        if q=='W27':
            keep(s,'cm/settings',resource('ConfigMap','settings',NS,data={'address':'db.studio'}))
            keep(s,'secret/login',resource('Secret','login',NS,stringData={'password':secret}))
            env=[ref('DB_HOST','configMap','config','address'),ref('DB_PASS','secret','logni','pass')]
        keep(s,'deploy/report',deploy('report',[container(env=env+[dict(name='TZ',value='UTC')])],NS))
        if q=='W27':until(lambda:seen('report','CreateContainerConfigError'),'bad configuration reference')
        else:until(lambda:rolled('report',NS),'initial literal values')
    elif q=='W28':
        save(HOME/'queue.yaml','''apiVersion: apps/v1
kind: Deployment
metadata: {name: queue, namespace: dispatch}
spec:
  replicas: 1
  selector:
    matchLabels: {app: queue}
  template:
    metadata:
      labels: {app: queue}
    spec:
      containers:
        - name: web
          image: nginx:latets
          resources:
            requests: {cpu: 250m, memory: 256Mi}
            limits: {cpu: 100m, memory: 128Mi}
''')
        if get('ns/dispatch',optional=True):raise RuntimeError('Use a fresh cluster without dispatch')
    elif q=='W29':
        save(HOME/'health.yaml','''apiVersion: v1
kind: Pod
metadata: {name: health, namespace: studio}
spec:
  containers:
    - name: app
      image: nginx:1.27
      readinessProbe:
        exec:
          cmd: [test, -f, /etc/nginx/nginx.conf]
        periodSeconds: 4
      livenessProbe:
        tcpSocket:
          socket: {port: 80}
        periodSeconds: 8
''')
    elif q=='W30':
        keep(s,'cm/journal',resource('ConfigMap','journal',NS,data={'log.txt':'ready '+s['token']+'\n'}))
        c=container(volumeMounts=[dict(name='feed',mountPath='/config',readOnly=True)])
        c.update(command=['shell','-c'],args=['tail -f /config/log.txt'])
        create(pod('tail',NS,[c],volumes=[dict(name='feed',configMap={'name':'journal'})]))
        until(lambda:any(c.get('state',{}).get('waiting',{}).get('reason') in
                  ('RunContainerError','CrashLoopBackOff','CreateContainerError','StartError') or c.get('restartCount',0)>0
                  for c in fetch('pod/tail').get('status',{}).get('containerStatuses',[])), 'invalid executable')
    elif q=='W32':
        keep(s,'deploy/site',deploy('site',[dict(name='app',image=NG)],NS))
        until(lambda:rolled('site',NS),'first revision')
        set_image('site','nginx:1.28')
        set_image('site','nginx:1.29')
        s['history']=history()
    elif q=='W33':
        keep(s,'pod/beacon',pod('beacon',NS,[server(s['token'])],labels={'team':'ops'}))
        keep(s,'svc/beacon',service('beacon',NS))
        spec=pod('test',NS,[container(cmd='wget -T 3 -qO- http://obsolete')],restartPolicy='Never')['spec']
        job={'spec':{'backoffLimit':0,'template':{'spec':spec}}}
        cj=resource('CronJob','pulse',NS,'batch/v1',spec=dict(schedule='0 0 * * *',jobTemplate=job))
        keep(s,'cronjob/pulse',cj)
        until(lambda:ready('beacon',NS),'healthy target')
        wait_for_dns('beacon','beacon')
        k('-n',NS,'create','job','broken','--from=cronjob/pulse')
        until(lambda:fetch('job/broken')['status'].get('failed',0)>0,'failed monitor job')
    elif q=='W34':
        c=container(cmd='echo "$REGION"; sleep 3600',env=[dict(name='REGION',value='old')])
        create(pod('banner',NS,[c],labels={'track':'live'}))
        until(lambda:ready('banner',NS) and logs('banner')=='old','old log value')
    elif q=='W35':
        keep(s,'deploy/cache',deploy('cache',[dict(name='app',image=NG)],NS,0))
        until(lambda:fetch('deploy/cache')['metadata']['annotations'].get('deployment.kubernetes.io/revision')=='1','zero replica revision')
    else:raise ValueError(q)


def history():
    owner=uid(fetch('deploy/site'))
    return {rs['metadata']['annotations']['deployment.kubernetes.io/revision']:
            (uid(rs),rs['spec']['template']['spec']['containers'][0]['image'])
            for rs in get('rs',NS)['items'] if rs['metadata']['ownerReferences'][0]['uid']==owner}


def same_manifest(name,kind):
    import json
    raw=json.loads(k('create','--dry-run=client','-f',str(HOME/name),'-o','json'))
    obj=get(kind+'/'+raw['metadata']['name'],raw['metadata']['namespace'])
    def subset(x,y):
        if isinstance(x,dict):return all(v is None or (key in y and subset(v,y[key])) for key,v in x.items())
        if isinstance(x,list):return len(x)<=len(y) and all(subset(v,y[i]) for i,v in enumerate(x))
        return x==y
    return subset(raw['spec'],obj['spec'])


def check(q,s):
    if q in ('W27','W31'):
        if not stored(s,'deploy/report') or not rolled('report',NS):return False
        c=fetch('deploy/report')['spec']['template']['spec']['containers'][0]
        env={v['name']:v for v in c['env']}
        if c['name']!='app' or c['image']!=BUSY or env['TZ']['value']!='UTC' or c.get('envFrom'):return False
        if q=='W27':
            if not (stored(s,'cm/settings') and stored(s,'secret/login')
                    and env['DB_HOST']==ref('DB_HOST','configMap','settings','address')
                    and env['DB_PASS']==ref('DB_PASS','secret','login','password')):return False
        else:
            data=fetch('secret/login')['data']
            if env['DB_HOST']!=ref('DB_HOST','secret','login','DB_HOST') or env['DB_PASS']!=ref('DB_PASS','secret','login','DB_PASS'):return False
            f=HOME/'password.txt'
            if not f.is_file() or f.is_symlink() or f.stat().st_size>100 or f.read_bytes()!=('db-'+s['token']).encode():return False
            if base64.b64decode(data['DB_PASS'])!=f.read_bytes():return False
        return (run('deploy/report','printenv','DB_PASS')=='db-'+s['token']
                and run('deploy/report','printenv','DB_HOST')=='db.studio')
    if q=='W28':
        c=get('deploy/queue','dispatch')['spec']['template']['spec']['containers'][0]
        return (c['image']==NG and c['name']=='web' and rolled('queue','dispatch') and
                c['resources']['requests']=={'cpu':'50m','memory':'64Mi'} and
                c['resources']['limits']=={'cpu':'100m','memory':'128Mi'} and same_manifest('queue.yaml','deploy'))
    if q=='W29':
        c=fetch('pod/health')['spec']['containers'][0]
        return (ready('health',NS) and c['name']=='app' and c['image']==NG and
                c['readinessProbe']['exec']['command']==['test','-f','/etc/nginx/nginx.conf'] and
                c['readinessProbe']['periodSeconds']==4 and c['livenessProbe']['tcpSocket']['port']==80 and
                c['livenessProbe']['periodSeconds']==8 and same_manifest('health.yaml','pod'))
    if q=='W30':
        p=fetch('pod/tail')['spec']
        c=p['containers'][0]
        return (stored(s,'cm/journal') and c['image']==BUSY and c['name']=='app' and ready('tail',NS)
                and c['command'][-1]=='-c' and c['args']==['tail -f /config/log.txt']
                and any(v['name']=='feed' and v['configMap']['name']=='journal' for v in p['volumes'])
                and any(v['name']=='feed' and v['mountPath']=='/config' and v.get('readOnly') for v in c['volumeMounts'])
                and logs('tail')=='ready '+s['token'])
    if q=='W32':
        old=s['history']
        current=history()
        v=fetch('deploy/site')['metadata']['annotations']['deployment.kubernetes.io/revision']
        return (stored(s,'deploy/site') and len(old)==3 and int(v)>3 and list(current[v])==list(old['2'])
                and answer('history.txt')==str(len(old))+','+old['2'][1] and rolled('site',NS,3))
    if q=='W33':
        if not all(stored(s,key) for key in ['pod/beacon','svc/beacon','cronjob/pulse']):return False
        spec=fetch('cronjob/pulse')['spec']
        j=fetch('job/confirm')
        command=spec['jobTemplate']['spec']['template']['spec']['containers'][0]['command']
        return (spec['schedule']=='* * * * *' and not spec.get('suspend') and
                command==['sh','-c','wget -T 3 -qO- http://beacon'] and
                j['spec']['template']['spec']['containers'][0]['command']==command and
                j['status'].get('succeeded')==1 and logs('job/confirm')==s['token']
                and fetch('svc/beacon')['spec']['selector']=={'app':'beacon'}
                and fetch('pod/beacon')['metadata']['labels'].get('team')=='ops')
    if q=='W34':
        p=fetch('pod/banner')
        c=p['spec']['containers'][0]
        return (p['metadata']['labels']['track']=='live' and c['name']=='app' and c['image']==BUSY and
                c['command']==['sh','-c','echo "$REGION"; sleep 3600'] and ready('banner',NS)
                and run('banner','printenv','REGION')=='east' and logs('banner')=='east')
    if q=='W35':
        d=fetch('deploy/cache')
        return (stored(s,'deploy/cache') and rolled('cache',NS,3) and
                d['spec']['strategy']['rollingUpdate']=={'maxSurge':'50%','maxUnavailable':'25%'} and
                d['spec']['template']['spec']['containers'][0]['image']=='nginx:1.28'
                and int(d['metadata']['annotations']['deployment.kubernetes.io/revision'])>=2)
    return False

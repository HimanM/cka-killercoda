"""Isolated event, log and volume exercises for a fresh Kubernetes playground."""
import json
from exam import HOME, call, get, k, save
from workloads import (BUSY, container, create, ns_init, pod, ready, require,
                       resource, stage_crash, until)

IDS = 'T30 T31 T32 T33 S10 S11 S12 S13'.split()
HOST = 'kubernetes.io/hostname'
PAIR = ('ops-blue', 'ops-green')
NS = 'vault'


def uid(o):
    return o['metadata']['uid']


def answer(name):
    f = HOME / name
    return f.read_text().strip() if f.is_file() and not f.is_symlink() and f.stat().st_size <= 8192 else ''


def has_event(ns, obj, reason, event_type=None):
    # Events for a previous object with this name must never satisfy startup.
    events = json.loads(k('-n', ns, 'get', 'events', '--field-selector',
                         'involvedObject.uid='+uid(obj), '-o', 'json'))['items']
    return any(ev['reason']==reason and (event_type is None or ev['type']==event_type)
               for ev in events)


def logs(ns, name, previous=False):
    return k('-n', ns, 'logs', name, '-c', 'app', *(['--previous'] if previous else []))


def setup(q, s):
    if q.startswith('S'):
        return storage(q, s)
    if q == 'T32':
        ns_init(s, 'dispatch')
        # Archive the real output of the first Pod, then reuse its name.
        ident = s['ns']['dispatch'][:8]
        old = create(pod('relay','dispatch',[container(cmd=f'echo "ERROR shipment={ident} queue=blocked"; exit 9')],
                         restartPolicy='Never'))
        until(lambda:get('pod/relay','dispatch')['status']['phase']=='Failed','first relay exit')
        line = logs('dispatch','relay')
        require(line==f'ERROR shipment={ident} queue=blocked','Missing first relay log')
        save(HOME/'relay-before.log',line+'\n')
        save(HOME/'relay-before.uid',uid(old)+'\n')
        require(uid(get('pod/relay','dispatch'))==uid(old),'Relay identity changed')
        k('-n','dispatch','delete','pod','relay','--wait=true','--timeout=15s')
        new=create(pod('relay','dispatch',[container(cmd='echo "INFO queue=ready"; sleep 7200')]))
        until(lambda:ready('relay','dispatch') and logs('dispatch','relay')=='INFO queue=ready','replacement relay')
        require(uid(new)!=uid(old),'Expected a replacement Pod')
        s.update(before=uid(old), after=uid(new), archived=line)
        return

    ns_init(s,*PAIR)
    name = {'T30':'batch','T31':'checkout','T33':'invoice'}[q]
    s['pods']={}
    for n in PAIR:
        blue = n==PAIR[0]
        if q=='T30':
            spec={'nodeSelector':{'lab.example/queue':'retired'}} if blue else {}
            o=pod(name,n,**spec)
        elif q=='T31':
            audit=container('audit','echo "INFO id=42 audit=recorded"; sleep 7200')
            if blue:
                o=pod(name,n,[container(cmd='echo "INFO id=42 status=ok"; sleep 7200'),audit])
            else:
                detail='ERROR id=42 upstream=bank trace='+s['ns'][n][:8]
                o=pod(name,n,[container(cmd=f'echo "INFO id=41 status=ok"; echo "{detail}"; sleep 3; exit 12'),audit])
                stage_crash(o['spec'])
                cmd=o['spec']['containers'][0]['command']
                cmd[2]=cmd[2].replace('exec sleep 7200','echo "INFO id=42 retry=waiting"; exec sleep 7200')
                s['trace']=detail
        else:
            if blue:
                create(resource('ConfigMap','billing',n,data={'mode':'test'}))
            o=pod(name,n,[container(volumeMounts=[dict(name='settings',mountPath='/etc/billing')])],
                  volumes=[dict(name='settings',configMap={'name':'billing'})])
        s['pods'][n]=uid(create(o))
    good,bad=PAIR[::-1] if q=='T30' else PAIR
    until(lambda:ready(name,good), 'healthy comparison Pod')
    if q=='T31':
        def previous_available():
            c=next((x for x in get('pod/checkout',bad)['status'].get('containerStatuses',[]) if x['name']=='app'),{})
            return (c.get('restartCount')==1 and 'running' in c.get('state',{}) and
                    'retry=waiting' in logs(bad,name) and s['trace'] in logs(bad,name,True).splitlines())
        until(previous_available,'previous and current checkout logs')
    else:
        reason='FailedScheduling' if q=='T30' else 'FailedMount'
        until(lambda:has_event(bad,get('pod/'+name,bad),reason,'Warning'),reason+' event')


def check(q,s):
    if q.startswith('S'):
        return check_storage(q,s)
    if q=='T32':
        return (uid(get('pod/relay','dispatch'))==s['after'] and ready('relay','dispatch') and
                answer('relay.ids').split()==[s['before'],s['after']] and
                answer('relay.error')==s['archived'] and answer('relay-before.log')==s['archived'] and
                answer('relay-before.uid')==s['before'])
    name={'T30':'batch','T31':'checkout','T33':'invoice'}[q]
    if any(uid(get('pod/'+name,n))!=s['pods'][n] for n in PAIR):
        return False
    if q=='T30':
        return (answer('warning.txt').splitlines()==['ops-blue batch FailedScheduling'] and
                not get('pod/batch',PAIR[0])['spec'].get('nodeName') and ready(name,PAIR[1]))
    if q=='T31':
        return (answer('trace.log')==s['trace'] and answer('source.txt')=='ops-green checkout app' and
                s['trace'] in logs(PAIR[1],name,True).splitlines())
    return (answer('mount.txt')=='ops-green invoice FailedMount' and
            all(ready(name,n) and k('-n',n,'exec',name,'--','cat','/etc/billing/mode')==mode
                for n,mode in zip(PAIR,('test','prod'))))


def claim(name, sc, size):
    return resource('PersistentVolumeClaim',name,NS,spec=dict(storageClassName=sc,
                    accessModes=['ReadWriteOnce'], resources={'requests':{'storage':size}}))


def user_pod(name, claim_name, cmd='sleep 7200'):
    return pod(name,NS,[container(cmd=cmd,volumeMounts=[dict(name='files',mountPath='/data')])],
               volumes=[dict(name='files',persistentVolumeClaim=dict(claimName=claim_name))])


def worker_hostname():
    # API readiness can precede worker registration and CNI readiness.
    candidates = []
    def find_worker():
        for node in get('nodes')['items']:
            labels = node['metadata']['labels']
            if ('node-role.kubernetes.io/control-plane' in labels or
                    node['spec'].get('unschedulable') or not labels.get(HOST)):
                continue
            if any(c['type']=='Ready' and c['status']=='True'
                   for c in node.get('status', {}).get('conditions', [])):
                candidates.append(labels[HOST])
                return True
        return False
    until(find_worker, 'a Ready, schedulable worker with a hostname label')
    return candidates[0]


def local_volume(q, s, name, sc):
    # A writable, per-attempt directory on the disposable worker only. Never
    # expose a parent directory, pre-existing disk or kubelet data to a Pod.
    host=worker_hostname()
    path='/var/local/cka-'+s['ns'][NS]
    s.update(host=host,path=path,marker='ledger-'+s['ns'][NS][:8])
    seed=pod('seed',NS,[container(cmd='echo '+s['marker']+' > /disk/record; sleep 7200',
                 volumeMounts=[dict(name='disk',mountPath='/disk')])],nodeSelector={HOST:host},
                 volumes=[dict(name='disk',hostPath=dict(path=path,type='DirectoryOrCreate'))])
    create(seed)
    until(lambda:ready('seed',NS) and k('-n',NS,'exec','seed','--','cat','/disk/record')==s['marker'],'training file')
    if q=='S11':
        save(HOME/'disk.txt',f'hostname={host}\npath={path}\n')
        return
    affinity={'required':{'nodeSelectorTerms':[{'matchExpressions':[{'key':HOST,'operator':'In','values':[host]}]}]}}
    pv=resource('PersistentVolume',name,spec=dict(storageClassName=sc,capacity={'storage':'1Gi'},
             accessModes=['ReadWriteOnce'],persistentVolumeReclaimPolicy='Retain',local={'path':path},
             nodeAffinity=affinity))
    s['volume']=uid(create(pv))
    until(lambda:get('pv/'+name)['status']['phase']=='Available','Available training volume')


def storage(q,s):
    ns_init(s,NS)
    name={'S10':'cka-cache','S11':'cka-ledger','S12':'cka-archive','S13':'cka-session'}[q]
    require(not get('pv/'+name,optional=True),'Training volume already exists')
    s['name']=name
    if q=='S10':
        require(not get('sc/cka-wait',optional=True),'Class cka-wait already exists')
        local_volume(q,s,name,'cka-wait')
        s['consumer']=uid(create(user_pod('reader','cache')))
    elif q=='S11':
        local_volume(q,s,name,'')
        c=claim('ledger','','1Gi')
        c['spec']['volumeName']=name
        s['claim']=uid(create(c))
        s['consumer']=uid(create(user_pod('reader','ledger')))
    elif q=='S12':
        local_volume(q,s,name,'')
        c=claim('archive','','2Gi')
        c['spec']['selector']={'matchLabels':{'lab.example/volume':'archive'}}
        k('label','pv',name,'lab.example/volume=archive')
        empty=create(c)
        s['empty']=uid(empty)
        # The PV controller reports no match as Normal/FailedBinding on 1.37.
        until(lambda:has_event(NS,empty,'FailedBinding'),'FailedBinding for empty claim')
    else:
        require(not get('sc/cka-session',optional=True),'Class cka-session already exists')
        # Prefer an installed local-path provisioner. Native playgrounds vary.
        local=any(x['provisioner']=='rancher.io/local-path' for x in get('sc')['items'])
        dynamic=local and any('local-path-provisioner' in x['metadata']['name'] and x.get('status',{}).get('availableReplicas',0)
                              for x in json.loads(k('get','deploy','-A','-o','json'))['items'])
        provisioner='rancher.io/local-path' if dynamic else 'kubernetes.io/no-provisioner'
        create(resource('StorageClass',name,api='storage.k8s.io/v1',provisioner=provisioner,
                        volumeBindingMode='WaitForFirstConsumer',reclaimPolicy='Retain'))
        if not dynamic:local_volume(q,s,name,name)
        s['claim']=uid(create(claim('exports',name,'1Gi')))
        s['receipt']='export-'+s['ns'][NS][:8]
        writer=user_pod('writer','exports','echo '+s['receipt']+' > /data/receipt')
        writer['spec']['restartPolicy']='Never'
        orig=create(writer)
        until(lambda:get('pod/writer',NS)['status']['phase']=='Succeeded','writer and volume',200)
        v=get('pvc/exports',NS)['spec']['volumeName']
        s.update(name=v,volume=uid(get('pv/'+v)))
        require(uid(get('pod/writer',NS))==uid(orig),'Writer changed')
        k('-n',NS,'delete','pod','writer','--wait=true','--timeout=15s')


def check_storage(q,s):
    key={'S10':'cache','S11':'ledger','S12':'archive','S13':'exports'}[q]
    c=get('pvc/'+key,NS)
    p=get('pv/'+s['name'])
    spec=p['spec']
    if not (c['status']['phase']=='Bound' and p['status']['phase']=='Bound' and
            c['spec']['volumeName']==s['name'] and spec['claimRef']['uid']==uid(c) and
            spec['persistentVolumeReclaimPolicy']=='Retain' and c['spec']['accessModes']==['ReadWriteOnce']):
        return False
    if 'volume' in s and uid(p)!=s['volume']:return False
    if 'claim' in s and uid(c)!=s['claim']:return False
    if q=='S10':
        sc=get('sc/cka-wait')
        if not (c['spec']['storageClassName']=='cka-wait' and c['spec']['resources']['requests']['storage']=='512Mi'
                and not c['spec'].get('selector') and sc['provisioner']=='kubernetes.io/no-provisioner'
                and sc['volumeBindingMode']=='WaitForFirstConsumer' and sc['reclaimPolicy']=='Retain'
                and sc['metadata'].get('annotations',{}).get('storageclass.kubernetes.io/is-default-class')!='true'):
            return False
    if q=='S11':
        terms=spec['nodeAffinity']['required']['nodeSelectorTerms']
        if not (spec['local']['path']==s['path'] and not spec.get('storageClassName')
                and spec['capacity']['storage']=='1Gi' and spec['accessModes']==['ReadWriteOnce']
                and terms==[dict(matchExpressions=[dict(key=HOST,operator='In',values=[s['host']])])]):return False
    if q=='S12':
        return (uid(c)!=s['empty'] and not c['spec'].get('storageClassName') and
                c['spec']['resources']['requests']['storage']=='1Gi' and
                c['spec']['selector']=={'matchLabels':{'lab.example/volume':'archive'}} and
                answer('binding.txt')=='FailedBinding')
    reader=get('pod/reader',NS)
    if not ready('reader',NS):return False
    if q=='S13':
        cs=reader['spec']['containers']
        if len(cs)!=1 or cs[0]['name']!='app' or cs[0]['image']!=BUSY:return False
        source=next(v for v in reader['spec']['volumes'] if v['name']=='files')
        mount=next(v for v in cs[0]['volumeMounts'] if v['name']=='files')
        return (source['persistentVolumeClaim']['claimName']=='exports' and mount['mountPath']=='/data'
                and mount.get('readOnly') and not mount.get('subPath') and
                answer('receipt.txt')==s['receipt'] and k('-n',NS,'exec','reader','--','cat','/data/receipt')==s['receipt'])
    return uid(reader)==s['consumer'] and k('-n',NS,'exec','reader','--','cat','/data/record')==s['marker']

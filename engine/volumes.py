"""Static disk construction, CSI expansion and mount checks on disposable nodes."""
from pathlib import Path
from field import (HOME, NS, BUSY, CONTROL, HOST, uid, k, get, create, keep, put,
                   resource, container, pod, ready, require, until, worker_hostname,
                   has_event, save, answer)
from evidence import claim, local_volume, user_pod, NS as VAULT


def pv(name):
    return get('pv/'+name)


def pvc(name):
    return get('pvc/'+name,VAULT)


def reader():
    return get('pod/reader',VAULT)


def mounted(name,path):
    return k('-n',VAULT,'exec','reader','-c',name,'--','cat','/data/'+path)


def setup(q,s):
    from workloads import ns_init
    ns_init(s,VAULT)
    s['marker']='check-'+s['ns'][VAULT][:8]
    s['host']=worker_hostname()
    if q=='S14':
        require(not get('sc/cka-manual',optional=True) and not get('pv/cka-disk',optional=True),'Existing training resources')
        save(HOME/'worker.txt',s['host']+'\n')
        save(HOME/'value.txt',s['marker']+'\n')
        return
    if q=='S15':
        from native_control import playground
        import os
        require(playground() or (os.getenv('GITHUB_ACTIONS')=='true' and s['context']=='kind-p6'),
                'Use the disposable hosted lab for the CSI test driver')
        require(not get('csidriver/hostpath.csi.k8s.io',optional=True),'Existing CSI test driver')
        driver=Path(__file__).parent/'fixtures/csi/resize.yaml'
        k('-n','default','create','-f',str(driver))
        until(lambda:get('sts/csi-hostpathplugin','default')['status'].get('readyReplicas')==1,'CSI provisioner and resizer',360)
        create(resource('StorageClass','cka-grow',api='storage.k8s.io/v1',provisioner='hostpath.csi.k8s.io',
                        volumeBindingMode='Immediate',reclaimPolicy='Retain',allowVolumeExpansion=True))
        s['claim']=put(claim('data','cka-grow','32Mi'))
        until(lambda:pvc('data')['status']['phase']=='Bound','CSI binding',180)
        s['volume']=uid(pv(pvc('data')['spec']['volumeName']))
        s['reader']=put(user_pod('reader','data','echo '+s['marker']+' > /data/record; sleep 7200'))
        until(lambda:ready('reader',VAULT) and mounted('app','record')==s['marker'],'original data',180)
        return
    if q=='S16':
        cp=next(n for n in get('nodes')['items'] if CONTROL in n['metadata']['labels'])
        s['cp']=cp['metadata']['name']
        s['host']=cp['metadata']['labels'][HOST]
        s['taints']=cp['spec'].get('taints',[])
        require(any(t['key']==CONTROL and t['effect']=='NoSchedule' for t in s['taints']),'Expected control-plane taint')
        path='/var/local/receipt-'+s['ns'][VAULT]
        aff={'required':{'nodeSelectorTerms':[{'matchExpressions':[dict(key=HOST,operator='In',values=[s['host']])]}]}}
        s['volume']=put(resource('PersistentVolume','cka-share',spec=dict(storageClassName='',capacity={'storage':'1Gi'},
                          accessModes=['ReadWriteOnce'],persistentVolumeReclaimPolicy='Retain',nodeAffinity=aff,
                          hostPath=dict(path=path,type='DirectoryOrCreate'))))
        c=claim('data','','1Gi')
        c['spec']['volumeName']='cka-share'
        s['claim']=put(c)
        until(lambda:pvc('data')['status']['phase']=='Bound','bound share')
        s['reader']=put(user_pod('reader','data','echo '+s['marker']+' > /data/record; sleep 7200'))
        until(lambda:has_event(VAULT,reader(),'FailedScheduling'),'untolerated control plane taint')
        return
    local_volume(q,s,'cka-vault','')
    c=claim('backup','','1Gi')
    c['spec'].update(volumeName='cka-vault',accessModes=['ReadWriteMany'])
    s['old']=put(c)
    put(user_pod('reader','backups'))
    until(lambda:has_event(VAULT,reader(),'FailedScheduling') and pvc('backup')['status']['phase']=='Pending','misnamed volume and pending claim')


def check(q,s):
    name={'S14':'disk','S15':'data','S16':'data','S17':'backup'}[q]
    c=pvc(name)
    v=pv(c['spec']['volumeName'])
    r=reader()
    spec=r['spec']
    cs={x['name']:x for x in spec['containers']}
    m=next(x for x in cs['app']['volumeMounts'] if x['mountPath']=='/data')
    src=next(x for x in spec['volumes'] if x['name']==m['name'])['persistentVolumeClaim']
    if not (src['claimName']==name and not m.get('readOnly') and not src.get('readOnly') and
            c['status']['phase']==v['status']['phase']=='Bound' and v['spec']['claimRef']['uid']==uid(c)
            and c['spec']['accessModes']==['ReadWriteOnce'] and ready('reader',VAULT)):return False
    if 'claim' in s and uid(c)!=s['claim']:return False
    if 'volume' in s and uid(v)!=s['volume']:return False
    if q=='S14':
        sc=get('sc/cka-manual')
        return (sc['provisioner']=='kubernetes.io/no-provisioner' and sc['volumeBindingMode']=='Immediate'
                and sc['reclaimPolicy']=='Retain' and sc['allowVolumeExpansion'] is True
                and c['spec']['storageClassName']==v['spec']['storageClassName']=='cka-manual'
                and v['metadata']['name']=='cka-disk' and v['spec']['capacity']['storage']=='1Gi'
                and v['spec']['persistentVolumeReclaimPolicy']=='Retain' and v['spec']['accessModes']==['ReadWriteOnce']
                and v['spec']['hostPath']=={'path':'/var/local/cka-disk','type':'DirectoryOrCreate'}
                and c['spec']['resources']['requests']['storage']=='512Mi' and cs['app']['image']==BUSY
                and m['name']=='files' and spec['nodeSelector'][HOST]==s['host'] and mounted('app','record')==s['marker'])
    if mounted('app','record')!=s['marker']:return False
    if q=='S15':
        # The external resizer can report capacity in bytes while the claim uses Mi.
        sizes=[c['spec']['resources']['requests']['storage'],c['status']['capacity']['storage'],v['spec']['capacity']['storage']]
        return (uid(r)==s['reader'] and all(x in ('64Mi','65536Ki','67108864') for x in sizes)
                and not any(x['status']=='True' for x in c['status'].get('conditions',[]))
                and v['spec']['csi']['driver']=='hostpath.csi.k8s.io' and answer('record.txt')==s['marker'])
    if q=='S16':
        a=cs['audit']
        return (set(cs)=={'app','audit'} and a['image']==cs['app']['image']==BUSY and m['name']=='files'
                and spec['nodeName']==s['cp'] and get('node/'+s['cp'])['spec']['taints']==s['taints']
                and any(t.get('key')==CONTROL and t.get('effect')=='NoSchedule' and t.get('operator')=='Exists'
                        for t in spec['tolerations'])
                and any(v['name']=='files' and v['mountPath']=='/data' and v.get('readOnly') for v in a['volumeMounts'])
                and mounted('audit','record')==s['marker'])
    return (uid(c)!=s['old'] and c['spec']['resources']['requests']['storage']=='1Gi'
            and not c['spec'].get('storageClassName') and cs['app']['image']==BUSY and m['name']=='files')

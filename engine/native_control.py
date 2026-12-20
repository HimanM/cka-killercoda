"""Reversible static Pod exercises confined to fresh Killercoda kubeadm machines."""
from pathlib import Path
import hashlib, os, socket, subprocess, shutil
from workloads import require,until,create,resource
from exam import HOME,call,k,get
MAN=Path('/etc/kubernetes/manifests')
RESCUE=HOME/'cka-recovery'
CA=Path('/etc/kubernetes/pki/ca.crt')
def playground():
    if os.geteuid()!=0 or socket.gethostname().split('.')[0]!='controlplane':return False
    for item in Path('/proc').glob('[0-9]*/comm'):
        try:
            if item.read_text().strip().startswith(('kc-terminal','runtime-scenari')):return True
        except OSError:continue
    return False
def containers(component):
    return call('crictl','ps','--name',component,'-q')
def digest(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()
def healthy():
    return k('get','--raw=/readyz')=='ok'
def preflight(s):
    require(playground(),'Use a new Killercoda two-node scenario on controlplane. No host change made.')
    require(not RESCUE.exists() and not RESCUE.is_symlink(),'Existing recovery files. Start a new scenario.')
    require(healthy() and call('systemctl','is-active','kubelet')=='active','Control plane is not ready')
    require({o['metadata']['name'] for o in get('nodes')['items']}=={'controlplane','node01'},'Expected controlplane and node01')
    until(lambda:all(any(c['type']=='Ready' and c['status']=='True' for c in n['status']['conditions']) for n in get('nodes')['items']),'both nodes Ready',160)
    require(k('get','ns','kube-system','-o','jsonpath={.metadata.uid}')==k('--kubeconfig=/etc/kubernetes/admin.conf','get','ns','kube-system','-o','jsonpath={.metadata.uid}'),'Unrelated context')
    require(not MAN.is_symlink() and len(get('pods','kube-system')['items'])>0,'Expected kubeadm manifests')
    require(containers('etcd') and containers('kube-apiserver'),'No running local etcd and API server')
    require(not get('ns/cka-proof',optional=True),'Existing proof namespace')
    s['context']=k('config','current-context')
    s['cluster']=get('ns/kube-system')['metadata']['uid']
    s['ca']=digest(CA)
    s['proof']=create(resource('Namespace','cka-proof'))['metadata']['uid']
    s['marker']=create(resource('ConfigMap','original','cka-proof',data={'state':'before'}))['metadata']['uid']
    RESCUE.mkdir(mode=0o700)
def failed_storage():
    p=subprocess.run(['kubectl','--request-timeout=9s','get','--raw=/readyz/etcd'],capture_output=True,text=True,timeout=13)
    return p.returncode!=0 and not containers('etcd')
def setup(q,s):
    preflight(s)
    f=MAN/'etcd.yaml'
    require(f.is_file() and not f.is_symlink() and '--data-dir=/var/lib/etcd' in f.read_text(),'Expected the stock local etcd manifest.')
    held=RESCUE/f.name
    s['manifest']=digest(f)
    if q=='T11':
        original=f.read_text()
        require(original.count('--data-dir=/var/lib/etcd')==1,'Unexpected etcd arguments')
        shutil.copy2(f,held)
        stage=RESCUE/'staged'
        shutil.copy2(f,stage)
        stage.write_text(original.replace('--data-dir=/var/lib/etcd','--data-dir-typo=/var/lib/etcd'))
        stage.replace(f)
    else:
        f.rename(held)
    try:
        until(failed_storage,'etcd stopped and API storage readiness failed',100)
    except BaseException:
        if held.exists():held.replace(f)
        raise
def check(q,s):
    require(playground() and digest(CA)==s['ca'],'Return to the original training node')
    if not (MAN/'etcd.yaml').is_file() or not containers('etcd'):return False
    if not healthy() or k('config','current-context')!=s['context']:return False
    marker=get('cm/original','cka-proof')
    return (get('ns/kube-system')['metadata']['uid']==s['cluster'] and get('ns/cka-proof')['metadata']['uid']==s['proof']
            and marker['metadata']['uid']==s['marker'] and marker['data']['state']=='before'
            and k('get','--raw=/readyz/etcd')=='ok')

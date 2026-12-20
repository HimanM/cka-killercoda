"""Isolated loopback etcd members for quorum and quota labs. Never change kubeadm membership."""
import json,os,subprocess
from pathlib import Path
from exam import call
from workloads import require,until
from native_control import RESCUE
CLIENT='http://127.0.0.1:16379'
ARCHIVE='etcd-v3.7.0-linux-amd64'
def ctl(*args,seconds=9):
    return call('etcdctl','--endpoints='+CLIENT,'--dial-timeout=2s','--command-timeout=5s',*args,seconds=seconds)
def launch(q,s):
    d=RESCUE
    tgz=str(d/'etcd.tgz')
    call('curl','-fLsS','--retry','2','https://github.com/etcd-io/etcd/releases/download/v3.7.0/'+ARCHIVE+'.tar.gz','-o',tgz,seconds=140)
    call('sha256sum','-c','-',data='b05cb07f5686dab8f9cdab89986b44f0dd24aaf5c627176aff325e21fa56f9f0  '+tgz+'\n')
    call('tar','-xzf',tgz,'-C',str(d),ARCHIVE+'/etcd')
    n=3 if q=='T13' else 1
    peers=','.join('lab%d=http://127.0.0.1:%d'%(i,16380+i*10) for i in range(n))
    procs=[]
    for i in range(n):
        peer='http://127.0.0.1:'+str(16380+i*10)
        url='http://127.0.0.1:'+str(16379+i*10)
        name='lab'+str(i)
        cmd=[str(d/ARCHIVE/'etcd'),'--name',name,'--data-dir',str(d/name),'--initial-cluster',peers,'--listen-client-urls',url,'--advertise-client-urls',url,'--listen-peer-urls',peer,'--initial-advertise-peer-urls',peer,'--initial-cluster-token=training-only','--log-level=warn']
        if q=='T14':cmd+=['--quota-backend-bytes=4194304']
        with (d/(name+'.log')).open('xb') as log:
            procs.append(subprocess.Popen(cmd,stdin=subprocess.DEVNULL,stdout=log,stderr=log,start_new_session=True))
    return procs
def setup(q,s):
    ps=launch(q,s)
    try:
        until(lambda:all(p.poll() is None for p in ps) and len(json.loads(ctl('member','list','-w','json'))['members'])==len(ps) and ctl('put','marker','before')=='OK','training quorum',35)
        s['id']=json.loads(ctl('get','marker','-w','json'))['header']['cluster_id']
        if q=='T13':
            ps[2].terminate();ps[2].wait(timeout=8)
            until(lambda:ctl('put','quorum','yes')=='OK','remaining quorum',30)
        else:
            for i in range(28):
                result=subprocess.run(['etcdctl','--endpoints='+CLIENT,'put','scratch'],input='x'*262144,capture_output=True,text=True,timeout=8)
                if result.returncode:break
            until(lambda:'NOSPACE' in ctl('alarm','list'),'training NOSPACE alarm',15)
    except BaseException:
        for p in ps:
            if p.poll() is None:p.terminate()
        raise
def check(q,s):
    if json.loads(ctl('get','marker','-w','json'))['header']['cluster_id']!=s['id'] or ctl('get','marker','--print-value-only')!='before':return False
    if q=='T13':
        f=RESCUE/'quorum.db'
        return len(json.loads(ctl('member','list','-w','json'))['members'])==3 and b'quorum' in f.read_bytes() and json.loads(call('etcdutl','snapshot','status',str(f),'-w','json'))['totalKey']>=2 and ctl('get','evidence','--print-value-only')=='committed'
    return not ctl('alarm','list') and ctl('get','write-test','--print-value-only')=='ok' and not ctl('get','scratch')

"""B1. Remove the stock Helm-managed Cilium installation only in a disposable lab."""
import ipaddress
import json
import re
from pathlib import Path

from exam import HOME, call, get, k
from native_control import preflight, healthy
from workloads import create, ns_init, pod, ready, require, until

SYSTEM = 'kube-system'
LAB = HOME / 'network'
CHART = LAB / 'cilium.tgz'
VALUES = LAB / 'values.yaml'
CONF = '/etc/cni/net.d'
FQDN = 'kubernetes.default.svc.cluster.local'


def hosts(node, script):
    if node == 'controlplane':
        return call('sh', '-ec', script, seconds=60)
    require(node == 'node01', 'Unexpected worker')
    return call('ssh', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=5',
                'node01', 'set -e; '+script, seconds=65)


def configs(node):
    return hosts(node, 'find /etc/cni/net.d -maxdepth 1 -type f '
                 r"\( -name '*.conf' -o -name '*.conflist' -o -name '*.json' \) -printf '%f\n'").splitlines()


def nodes():
    return {n['metadata']['name']: n for n in get('nodes')['items']}


def status(node):
    return next(c for c in node['status']['conditions'] if c['type']=='Ready')


def no_network():
    current = nodes()
    return len(current)==2 and all(status(n)['status']=='False' and
        'NetworkPluginNotReady' in status(n).get('message','') for n in current.values())


def helm_release():
    releases = json.loads(call('helm','list','-n',SYSTEM,'--filter','^cilium$','-o','json'))
    require(len(releases)==1 and releases[0]['status']=='deployed', 'Expected one deployed Cilium release')
    return releases[0]['chart']


def stage(s):
    # Run the destructive portion only after the native host and the exact provider
    # have been identified and the offline install has passed a client-side render.
    require(not LAB.exists() and not LAB.is_symlink(), 'Existing network directory')
    require(not get('ds/kube-proxy',SYSTEM,True), 'Unexpected proxy alongside Cilium')
    agent = get('ds/cilium',SYSTEM)
    require(agent['status']['numberReady']==2 and
            agent['metadata']['annotations'].get('meta.helm.sh/release-name')=='cilium',
            'Wait for both agents in a fresh stock Cilium lab')
    require(get('cm/cilium-config',SYSTEM)['data']['kube-proxy-replacement']=='true',
            'Expected Cilium Service routing')
    s['nodes'] = {name:n['metadata']['uid'] for name,n in nodes().items()}
    s['chart'] = helm_release()
    require(re.fullmatch(r'cilium-1\.\d+\.\d+',s['chart']), 'Unrecognized Cilium chart')
    s['agent'] = agent['metadata']['uid']
    for name in s['nodes']:
        require(configs(name)==['05-cilium.conflist'], 'Unexpected active CNI configuration on '+name)
        hosts(name,'test ! -e /root/cka-b1.conflist && test ! -L /root/cka-b1.conflist && '
                   'test -x /opt/cni/bin/cilium-cni && systemctl is-active containerd')
    LAB.mkdir(mode=0o700)
    call('curl','-fsSL','--retry','2','https://helm.cilium.io/'+s['chart']+'.tgz',
         '-o',str(CHART), seconds=100)
    settings = json.loads(call('helm','get','values','cilium','-n',SYSTEM,'-o','json'))
    require(settings.get('k8sServiceHost') and settings.get('k8sServicePort'),
            'Missing direct API endpoint in the stock Helm values')
    VALUES.write_text(call('helm','get','values','cilium','-n',SYSTEM,'-o','yaml')+'\n')
    call('helm','template','cilium',str(CHART),'-n',SYSTEM,'-f',str(VALUES),seconds=60)
    ns_init(s,'drill')  # waits for the actual default ServiceAccount
    require(healthy(), 'API unavailable before starting B1')
    try:
        call('helm','uninstall','cilium','-n',SYSTEM,'--timeout=120s',seconds=140)
        until(lambda: not get('ds/cilium',SYSTEM,True) and
              not k('get','pods','-n',SYSTEM,'-l','k8s-app=cilium','-o','name'),
              'removal of the old Cilium agents',120)
        for name in s['nodes']:
            if configs(name)==['05-cilium.conflist']:
                hosts(name,'mv /etc/cni/net.d/05-cilium.conflist /root/cka-b1.conflist')
            require(not configs(name), 'Unexpected additional network configuration')
            # containerd can retain the last valid CNI configuration in memory.
            hosts(name,'systemctl restart containerd')
        until(lambda: healthy() and no_network(), 'API up and both kubelets reporting missing CNI',130)
        probe = create(pod('probe','drill',nodeName=s['worker'],automountServiceAccountToken=False))
        s['probe'] = probe['metadata']['uid']
        require(not probe.get('status',{}).get('podIP') and no_network(), 'Probe unexpectedly networked')
    except BaseException:
        # Restore the exact release if staging fails. Never reset a node or flush networking.
        call('helm','upgrade','--install','cilium',str(CHART),'-n',SYSTEM,'-f',str(VALUES),seconds=150)
        raise


def setup(s):
    preflight(s)
    require(hosts('node01','hostname -s')=='node01', 'Expected stock SSH access to node01')
    s['worker']='node01'
    stage(s)


def check(s):
    current = nodes()
    if {name:n['metadata']['uid'] for name,n in current.items()} != s['nodes']:return False
    if not healthy() or any(status(n)['status']!='True' for n in current.values()):return False
    ds = get('ds/cilium', SYSTEM)
    if ds['metadata']['uid']==s['agent'] or helm_release()!=s['chart']:return False
    if any(ds['status'].get(f)!=2 for f in ('desiredNumberScheduled','numberReady','updatedNumberScheduled')):return False
    if get('cm/cilium-config',SYSTEM)['data'].get('kube-proxy-replacement')!='true':return False
    if get('ds/kube-proxy',SYSTEM,True):return False
    operator = get('deploy/cilium-operator',SYSTEM)
    if not operator['spec']['replicas'] or operator['status'].get('availableReplicas')!=operator['spec']['replicas']:return False
    if not get('deploy/coredns',SYSTEM)['status'].get('availableReplicas'):return False
    p = get('pod/probe','drill')
    if p['metadata']['uid']!=s['probe'] or p['spec'].get('hostNetwork') or not ready('probe','drill'):return False
    addr = ipaddress.ip_address(p['status']['podIP'])
    if str(addr)==p['status']['hostIP'] or p['spec']['nodeName']!=s['worker']:return False
    ip = get('svc/kubernetes','default')['spec']['clusterIP']
    lookup = k('-n','drill','exec','probe','--','nslookup',FQDN)
    return any(line.split()==['Address:',ip] for line in lookup.splitlines())

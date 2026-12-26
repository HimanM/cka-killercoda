"""Cluster-mode administration, runtime, certificate, drain, RBAC, and metrics labs."""
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from exam import HOME, call, get, k
from workloads import BUSY, container, create, deploy, ns_init, pod, require, rolled, until
from evidence import answer, uid, worker_hostname
from native_control import CA, RESCUE, digest, healthy, playground, preflight

IDS = ['A36', 'A37', 'A38', 'A39', 'A40', 'F16']

HOST = 'kubernetes.io/hostname'
CONTROL = 'node-role.kubernetes.io/control-plane'

CERT_CRDS_URL = 'https://github.com/cert-manager/cert-manager/releases/download/v1.19.3/cert-manager.crds.yaml'
CERT_CRDS_SHA256 = '69e0f1a136908e316de4706e69f03feef6f815c034820423f24175d7b6249075'

CRI_DEB_URL = 'https://github.com/Mirantis/cri-dockerd/releases/download/v0.3.20/cri-dockerd_0.3.20.3-0.debian-bullseye_amd64.deb'
CRI_DEB_SHA256 = '13fbed2aeab00abad67f67737af4fc129d052e9204772773b2db510fd724373e'

SYSCTL_KEYS = (
    'net.bridge.bridge-nf-call-iptables',
    'net.ipv6.conf.all.forwarding',
    'net.ipv4.ip_forward',
    'net.netfilter.nf_conntrack_max',
)
SYSCTL_WANT = {
    'net.bridge.bridge-nf-call-iptables': '1',
    'net.ipv6.conf.all.forwarding': '1',
    'net.ipv4.ip_forward': '1',
    'net.netfilter.nf_conntrack_max': '131072',
}

API_CERT = Path('/etc/kubernetes/pki/apiserver.crt')
KUBELET_CLIENT_CERT = Path('/etc/kubernetes/pki/apiserver-kubelet-client.crt')

METRICS_URL = 'https://github.com/kubernetes-sigs/metrics-server/releases/download/v0.9.2/components.yaml'
METRICS_SHA256 = '2c8b89d78dadd8e0b73c8d00a684d5e5e067f622616ef0f6af9b0278638cf504'


def _read_text(name, limit=65536):
    f = HOME / name
    if not f.is_file() or f.is_symlink():
        return ''
    size = f.stat().st_size
    if size == 0 or size > limit:
        return ''
    return f.read_text(encoding='utf-8', errors='ignore').strip()


def _cert_serial(path):
    out = call('openssl', 'x509', '-in', str(path), '-noout', '-serial')
    return out.split('=', 1)[1].strip().upper()


def _cert_enddate(path):
    out = call('openssl', 'x509', '-in', str(path), '-noout', '-enddate')
    raw = ' '.join(out.split('=', 1)[1].split())
    if raw.endswith((' GMT', ' UTC')):
        raw = raw.rsplit(' ', 1)[0]
    return int(datetime.strptime(raw, '%b %d %H:%M:%S %Y').replace(tzinfo=timezone.utc).timestamp())


def _served_serial(addr='127.0.0.1:6443'):
    conn = subprocess.run(
        ['openssl', 's_client', '-connect', addr, '-servername', 'kubernetes'],
        input='', text=True, capture_output=True, timeout=15,
    )
    if conn.returncode != 0 or '-----BEGIN CERTIFICATE-----' not in conn.stdout:
        return ''
    x509 = subprocess.run(
        ['openssl', 'x509', '-noout', '-serial'],
        input=conn.stdout, text=True, capture_output=True, timeout=10,
    )
    if x509.returncode != 0 or '=' not in x509.stdout:
        return ''
    return x509.stdout.split('=', 1)[1].strip().upper()


def _rollback_preflight():
    shutil.rmtree(RESCUE, ignore_errors=True)
    try:
        subprocess.run(
            ['kubectl', '--request-timeout=10s', 'delete', 'ns', 'cka-proof', '--ignore-not-found'],
            capture_output=True, text=True, timeout=20,
        )
    except (OSError, subprocess.SubprocessError):
        pass


def _node_proof_ok(s):
    if not healthy() or k('config', 'current-context') != s['context']:
        return False
    marker = get('cm/original', 'cka-proof')
    return (
        get('ns/kube-system')['metadata']['uid'] == s['cluster']
        and get('ns/cka-proof')['metadata']['uid'] == s['proof']
        and marker['metadata']['uid'] == s['marker']
        and marker['data']['state'] == 'before'
    )


def setup(q, s):
    if q not in IDS:
        raise RuntimeError('Unknown scenario ' + q)
    s.setdefault('ns', {})

    if q == 'A36':
        if not get('ns/cert-manager', optional=True):
            ns_init(s, 'cert-manager')
        else:
            ns_init(s)
            s['ns']['cert-manager'] = get('ns/cert-manager')['metadata']['uid']
        if not get('crd/certificates.cert-manager.io', optional=True):
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / 'cert-manager.crds.yaml'
                call('curl', '-fsSL', '--retry', '3', CERT_CRDS_URL, '-o', str(path), seconds=120)
                require(
                    hashlib.sha256(path.read_bytes()).hexdigest() == CERT_CRDS_SHA256,
                    'Incorrect cert-manager CRDs checksum',
                )
                call('kubectl', 'apply', '-f', str(path), seconds=150)

        def crds_ready():
            for name in ('certificates.cert-manager.io', 'issuers.cert-manager.io'):
                obj = get('crd/' + name, optional=True)
                conds = obj.get('status', {}).get('conditions', [])
                if not any(c.get('type') == 'Established' and c.get('status') == 'True' for c in conds):
                    return False
            return True

        until(crds_ready, 'Established cert-manager CRDs', 120)
        return

    if q == 'A37':
        deb = HOME / 'cri-dockerd.deb'
        require(playground(), 'Use a new Killercoda two-node scenario on controlplane. No host change made.')
        require(not deb.exists() and not deb.is_symlink(), 'Existing cri-dockerd.deb in home directory')
        preflight(s)
        downloaded = False
        changed_conntrack = False
        orig_conntrack = None
        try:
            stage = RESCUE / 'cri-dockerd.deb'
            call('curl', '-fsSL', '--retry', '3', CRI_DEB_URL, '-o', str(stage), seconds=180)
            require(digest(stage) == CRI_DEB_SHA256, 'Incorrect cri-dockerd package checksum')
            shutil.move(str(stage), str(deb))
            downloaded = True
            orig = {key: call('sysctl', '-n', key) for key in SYSCTL_KEYS}
            s['sysctl_orig'] = orig
            if orig['net.netfilter.nf_conntrack_max'] == '131072':
                orig_conntrack = orig['net.netfilter.nf_conntrack_max']
                call('sysctl', '-qw', 'net.netfilter.nf_conntrack_max=65536')
                changed_conntrack = True
        except BaseException:
            if changed_conntrack and orig_conntrack is not None:
                try:
                    subprocess.run(
                        ['sysctl', '-qw', f'net.netfilter.nf_conntrack_max={orig_conntrack}'],
                        capture_output=True, text=True, timeout=10,
                    )
                except (OSError, subprocess.SubprocessError):
                    pass
            if downloaded and deb.exists():
                deb.unlink()
            _rollback_preflight()
            raise
        return

    if q == 'A38':
        require(playground(), 'Use a new Killercoda two-node scenario on controlplane. No host change made.')
        require(API_CERT.is_file() and not API_CERT.is_symlink(), 'Missing kube-apiserver certificate')
        require(KUBELET_CLIENT_CERT.is_file() and not KUBELET_CLIENT_CERT.is_symlink(),
                'Missing apiserver-kubelet-client certificate')
        preflight(s)
        try:
            s['api_serial'] = _cert_serial(API_CERT)
            s['api_end'] = _cert_enddate(API_CERT)
            s['kubelet_client_serial'] = _cert_serial(KUBELET_CLIENT_CERT)
            require(_served_serial() == s['api_serial'], 'Running API server certificate mismatch')
        except BaseException:
            _rollback_preflight()
            raise
        return

    if q == 'A39':
        host = worker_hostname()
        nodes = get('nodes')['items']
        worker_node = next(
            n for n in nodes
            if CONTROL not in n['metadata'].get('labels', {})
            and n['metadata'].get('labels', {}).get(HOST) == host
        )
        node_name = worker_node['metadata']['name']
        require(not worker_node['spec'].get('unschedulable'), 'Worker node must be uncordoned')
        cp_nodes = [
            n['metadata']['name'] for n in nodes
            if CONTROL in n['metadata'].get('labels', {})
        ]
        require(bool(cp_nodes), 'Expected a control-plane node')
        ns_init(s, 'maintenance')
        s['worker_node'] = node_name
        s['worker_host'] = host
        s['cp_nodes'] = cp_nodes
        c = container(cmd='sleep 7200', volumeMounts=[dict(name='scratch', mountPath='/scratch')])
        affinity = {
            'nodeAffinity': {
                'preferredDuringSchedulingIgnoredDuringExecution': [
                    dict(
                        weight=100,
                        preference=dict(matchExpressions=[dict(key=HOST, operator='In', values=[host])]),
                    )
                ]
            }
        }
        d = deploy(
            'checkout',
            [c],
            'maintenance',
            replicas=2,
            volumes=[dict(name='scratch', emptyDir={})],
            terminationGracePeriodSeconds=1,
            tolerations=[dict(key=CONTROL, operator='Exists', effect='NoSchedule')],
            affinity=affinity,
        )
        s['deploy'] = uid(create(d))

        def on_worker():
            if not rolled('checkout', 'maintenance', 2):
                return False
            ps = [
                p for p in get('pods', 'maintenance')['items']
                if not p['metadata'].get('deletionTimestamp')
                and p['metadata'].get('labels', {}).get('app') == 'checkout'
                and p.get('spec', {}).get('nodeName') == node_name
                and any(cond.get('type') == 'Ready' and cond.get('status') == 'True'
                        for cond in p.get('status', {}).get('conditions', []))
            ]
            return len(ps) == 2

        until(on_worker, 'two Ready checkout Pods on worker', 180)
        return

    if q == 'A40':
        require(
            not get('clusterrole/workload-creator', optional=True),
            'ClusterRole workload-creator already exists',
        )
        ns_init(s, 'ci-ops', 'other-ops')
        return

    if q == 'F16':
        ctx = k('config', 'current-context')
        require(
            playground() or (os.getenv('GITHUB_ACTIONS') == 'true' and ctx == 'kind-p6'),
            'Use the disposable hosted lab for this metrics exercise',
        )
        if not get('apiservice/v1beta1.metrics.k8s.io', optional=True):
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / 'metrics-lab.yaml'
                call('curl', '-fsSL', '--retry', '3', METRICS_URL, '-o', str(path), seconds=120)
                require(
                    hashlib.sha256(path.read_bytes()).hexdigest() == METRICS_SHA256,
                    'Incorrect metrics-server manifest checksum',
                )
                k(
                    'create', '-f', '-',
                    data=path.read_text().replace(
                        '- --secure-port=',
                        '- --kubelet-insecure-tls\n        - --secure-port=',
                    ),
                )
        ns_init(s, 'perf-lab')
        specs = [
            ('worker-a', pod('worker-a', 'perf-lab', [container()], labels={'app': 'worker'})),
            ('worker-b', pod('worker-b', 'perf-lab',
                             [container(cmd='yes >/dev/null', resources={'limits': {'cpu': '200m'}})],
                             labels={'app': 'worker'})),
            ('worker-c', pod('worker-c', 'perf-lab', [container()], labels={'app': 'worker'})),
            ('noise-burner', pod('noise-burner', 'perf-lab',
                                 [container(cmd='yes >/dev/null', resources={'limits': {'cpu': '300m'}})],
                                 labels={'app': 'noise'})),
        ]
        s['pods'] = {name: uid(create(obj)) for name, obj in specs}

        def capture():
            out = k('-n', 'perf-lab', 'top', 'pods', '--no-headers')
            rows = {}
            for line in out.splitlines():
                cols = line.split()
                if len(cols) >= 3 and cols[1].endswith('m'):
                    rows[cols[0]] = int(cols[1][:-1])
            if set(rows) < {'worker-a', 'worker-b', 'worker-c', 'noise-burner'}:
                return False
            return rows['worker-b'] > max(rows['worker-a'], rows['worker-c']) and rows['worker-b'] > 0

        until(capture, 'Metrics API sample for perf-lab Pods', 300)
        return


def check(q, s):
    if q not in IDS:
        raise RuntimeError('Unknown scenario ' + q)

    if q == 'A36':
        if (not get('crd/certificates.cert-manager.io', optional=True)
                or not get('crd/issuers.cert-manager.io', optional=True)):
            return False
        crds = _read_text('cert-manager-crds.txt')
        subj = _read_text('cert-subject.txt')
        if not crds or not subj:
            return False
        required_crds = ('certificates', 'certificaterequests', 'issuers', 'clusterissuers')
        if not all(re.search(rf'(?<![a-z0-9.-]){r}(?:\.cert-manager\.io)?(?![a-z0-9.-])', crds)
                   for r in required_crds):
            return False
        return 'subject' in subj.lower() and ('organizations' in subj or 'countries' in subj) and 'FIELDS' in subj

    if q == 'A37':
        require(playground() and digest(CA) == s['ca'], 'Return to the original training node')
        if not _node_proof_ok(s):
            return False
        dpkg = subprocess.run(['dpkg', '-s', 'cri-dockerd'], capture_output=True, text=True, timeout=10)
        if dpkg.returncode != 0 or 'install ok installed' not in dpkg.stdout:
            return False
        en = subprocess.run(['systemctl', 'is-enabled', 'cri-docker.service'],
                            capture_output=True, text=True, timeout=10)
        if en.returncode != 0 or en.stdout.strip() != 'enabled':
            return False
        act = subprocess.run(['systemctl', 'is-active', 'cri-docker.service'],
                             capture_output=True, text=True, timeout=10)
        if act.returncode != 0 or act.stdout.strip() != 'active':
            has_docker = any(
                subprocess.run(['systemctl', 'cat', unit], capture_output=True, text=True, timeout=10).returncode == 0
                for unit in ('docker.service', 'docker.socket')
            )
            if has_docker:
                return False
            ts = subprocess.run(
                ['systemctl', 'show', '-p', 'ExecMainStartTimestampMonotonic', '--value', 'cri-docker.service'],
                capture_output=True, text=True, timeout=10,
            )
            val = ts.stdout.strip()
            if ts.returncode != 0 or not val.isdigit() or int(val) <= 0:
                return False
        for key, want in SYSCTL_WANT.items():
            res = subprocess.run(['sysctl', '-n', key], capture_output=True, text=True, timeout=10)
            if res.returncode != 0 or res.stdout.strip() != want:
                return False
        persisted = set()
        conf_files = [Path('/etc/sysctl.conf')]
        sysctl_d = Path('/etc/sysctl.d')
        if sysctl_d.is_dir():
            conf_files.extend(sorted(sysctl_d.glob('*.conf')))
        for conf in conf_files:
            if not conf.is_file():
                continue
            for raw_line in conf.read_text(encoding='utf-8', errors='ignore').splitlines():
                line = raw_line.strip()
                if not line or line.startswith(('#', ';')):
                    continue
                line = re.split(r'\s+[#;]', line, 1)[0].strip()
                if '=' not in line:
                    continue
                k_part, v_part = (part.strip() for part in line.split('=', 1))
                persisted.add((k_part, v_part))
        return all((key, want) in persisted for key, want in SYSCTL_WANT.items())

    if q == 'A38':
        require(playground() and digest(CA) == s['ca'], 'Return to the original training node')
        if not _node_proof_ok(s):
            return False
        expiry = _read_text('apiserver-cert-expiry.txt')
        if not expiry or 'apiserver' not in expiry:
            return False
        if not API_CERT.is_file() or not KUBELET_CLIENT_CERT.is_file():
            return False
        new_serial = _cert_serial(API_CERT)
        new_end = _cert_enddate(API_CERT)
        if new_serial == s['api_serial'] or new_end <= s['api_end']:
            return False
        if _cert_serial(KUBELET_CLIENT_CERT) != s['kubelet_client_serial']:
            return False
        return _served_serial() == new_serial

    if q == 'A39':
        worker = get('node/' + s['worker_node'])
        if worker['spec'].get('unschedulable') is not True:
            return False
        d = get('deploy/checkout', 'maintenance')
        if uid(d) != s['deploy'] or not rolled('checkout', 'maintenance', 2):
            return False
        cp_nodes = set(s.get('cp_nodes') or [
            n['metadata']['name'] for n in get('nodes')['items']
            if CONTROL in n['metadata'].get('labels', {})
        ])
        ps = [
            p for p in get('pods', 'maintenance')['items']
            if not p['metadata'].get('deletionTimestamp')
            and p['metadata'].get('labels', {}).get('app') == 'checkout'
        ]
        if any(p.get('spec', {}).get('nodeName') == s['worker_node'] for p in ps):
            return False
        ready_on_cp = [
            p for p in ps
            if p.get('spec', {}).get('nodeName') in cp_nodes
            and any(cond.get('type') == 'Ready' and cond.get('status') == 'True'
                    for cond in p.get('status', {}).get('conditions', []))
        ]
        return len(ready_on_cp) == 2

    if q == 'A40':
        if not get('sa/deployer', 'ci-ops', optional=True):
            return False
        cr = get('clusterrole/workload-creator', optional=True)
        if not cr or not cr.get('rules'):
            return False
        desired = {('deployments', 'create'), ('statefulsets', 'create'), ('daemonsets', 'create')}
        grants = set()
        for rule in cr['rules']:
            if rule.get('apiGroups') != ['apps'] or rule.get('resourceNames') or rule.get('nonResourceURLs'):
                return False
            for res in rule.get('resources') or []:
                for verb in rule.get('verbs') or []:
                    grants.add((res, verb))
        if grants != desired:
            return False
        rb = get('rolebinding/deployer-bind', 'ci-ops', optional=True)
        if not rb:
            return False
        ref = rb.get('roleRef', {})
        if (ref.get('kind') != 'ClusterRole' or ref.get('name') != 'workload-creator'
                or ref.get('apiGroup', 'rbac.authorization.k8s.io') != 'rbac.authorization.k8s.io'):
            return False
        subjects = rb.get('subjects') or []
        if len(subjects) != 1:
            return False
        subj = subjects[0]
        if (subj.get('kind') != 'ServiceAccount' or subj.get('name') != 'deployer'
                or subj.get('namespace', 'ci-ops') != 'ci-ops'):
            return False
        actor = '--as=system:serviceaccount:ci-ops:deployer'

        def can(ns, verb, res):
            p = subprocess.run(
                ['kubectl', 'auth', 'can-i', verb, res, actor, '-n', ns],
                text=True, capture_output=True, timeout=12,
            )
            out = p.stdout.strip()
            if out not in ('yes', 'no'):
                raise ValueError('Authorization check unavailable')
            return out

        return (
            all(can('ci-ops', 'create', res + '.apps') == 'yes'
                for res in ('deployments', 'statefulsets', 'daemonsets'))
            and all(can('other-ops', 'create', res + '.apps') == 'no'
                    for res in ('deployments', 'statefulsets', 'daemonsets'))
            and can('ci-ops', 'delete', 'deployments.apps') == 'no'
            and can('ci-ops', 'list', 'deployments.apps') == 'no'
            and can('ci-ops', 'get', 'secrets') == 'no'
        )

    if q == 'F16':
        if answer('top-worker.txt') != 'worker-b':
            return False
        pods_map = s.get('pods', {})
        if set(pods_map) != {'worker-a', 'worker-b', 'worker-c', 'noise-burner'}:
            return False
        return all(uid(get('pod/' + name, 'perf-lab')) == pod_uid for name, pod_uid in pods_map.items())

    return False

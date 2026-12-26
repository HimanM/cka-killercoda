"""Troubleshooting exercises T36-T43 for disposable CKA cluster playgrounds."""
import base64
import json
import re
import shlex
import shutil
import subprocess
import time
from pathlib import Path

from evidence import has_event, uid, worker_hostname
from exam import HOME, call, get, k
import native_control
import recovery
from workloads import BUSY, container, create, deploy, ns_init, pod, ready, require, resource, rolled, until

IDS = ['T36', 'T37', 'T38', 'T39', 'T40', 'T41', 'T42', 'T43']

HOST = 'kubernetes.io/hostname'
ADMIN_CONF = Path('/etc/kubernetes/admin.conf')
FRONT_PROXY_CA = Path('/etc/kubernetes/pki/front-proxy-ca.crt')
DROPINS = (
    '/etc/systemd/system/kubelet.service.d/10-kubeadm.conf',
    '/usr/lib/systemd/system/kubelet.service.d/10-kubeadm.conf',
)


def _pods(ns, app):
    return json.loads(k('-n', ns, 'get', 'pods', '-l', 'app=' + app, '-o', 'json'))['items']


def _ready_worker():
    found = []

    def _find():
        for node in get('nodes')['items']:
            labels = node.get('metadata', {}).get('labels', {})
            if ('node-role.kubernetes.io/control-plane' in labels
                    or node.get('spec', {}).get('unschedulable')
                    or not labels.get(HOST)):
                continue
            if any(c.get('type') == 'Ready' and c.get('status') == 'True'
                   for c in node.get('status', {}).get('conditions', [])):
                found.append((node['metadata']['name'], labels[HOST]))
                return True
        return False

    until(_find, 'a Ready, schedulable worker node')
    return found[0]


def _cert_sha256(pem_bytes):
    try:
        text = pem_bytes.decode('utf-8')
    except UnicodeDecodeError:
        return ''
    cp = subprocess.run(
        ['openssl', 'x509', '-noout', '-fingerprint', '-sha256'],
        input=text, text=True, capture_output=True, timeout=10,
    )
    return cp.stdout.strip() if cp.returncode == 0 else ''


def _mem_mib(qty):
    if not isinstance(qty, str) or not qty.strip():
        return None
    m = re.fullmatch(
        r'([0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?)\s*(Ki|Mi|Gi|Ti|Pi|Ei|k|M|G|T|P|E|m)?',
        qty.strip(),
    )
    if not m:
        return None
    num = float(m.group(1))
    unit = m.group(2) or ''
    scale = {
        '': 1, 'm': 1e-3,
        'k': 1e3, 'M': 1e6, 'G': 1e9, 'T': 1e12, 'P': 1e15, 'E': 1e18,
        'Ki': 1024, 'Mi': 1024**2, 'Gi': 1024**3,
        'Ti': 1024**4, 'Pi': 1024**5, 'Ei': 1024**6,
    }[unit]
    return (num * scale) / (1024**2)


def _can_i(verb, res, ns, actor):
    cp = subprocess.run(
        ['kubectl', 'auth', 'can-i', verb, res, '-n', ns, '--as=' + actor],
        capture_output=True, text=True, timeout=15,
    )
    return cp.stdout.strip()


def _http_ok(url):
    cp = subprocess.run(
        ['curl', '-sk', '--max-time', '5', url],
        capture_output=True, text=True, timeout=10,
    )
    return cp.returncode == 0 and cp.stdout.strip() == 'ok'


def setup(q, s):
    if q == 'T36':
        require(native_control.playground(), 'Use a new Killercoda two-node scenario on controlplane.')
        native_control.preflight(s)
        target = HOME / 'admin-lab.conf'
        require(not target.exists() and not target.is_symlink(), 'Existing ~/admin-lab.conf')
        require(ADMIN_CONF.is_file() and not ADMIN_CONF.is_symlink(), 'Missing /etc/kubernetes/admin.conf')
        require(FRONT_PROXY_CA.is_file() and not FRONT_PROXY_CA.is_symlink(), 'Missing front-proxy-ca.crt')
        s['admin_sha'] = native_control.digest(ADMIN_CONF)
        s['ca_sha'] = native_control.digest(native_control.CA)
        try:
            shutil.copyfile(ADMIN_CONF, target)
            target.chmod(0o600)
            cfg = json.loads(k('--kubeconfig=' + str(target), 'config', 'view', '--raw', '-o', 'json'))
            cname = cfg['clusters'][0]['name']
            server = cfg['clusters'][0]['cluster']['server']
            broken_server = re.sub(r':\d+(/|$)', r':6444\1', server, count=1)
            require(broken_server != server and ':6444' in broken_server, 'Unexpected cluster server URL')
            k(
                '--kubeconfig=' + str(target), 'config', 'set-cluster', cname,
                '--server=' + broken_server,
                '--certificate-authority=' + str(FRONT_PROXY_CA),
                '--embed-certs=true',
            )
            broken_cfg = json.loads(k('--kubeconfig=' + str(target), 'config', 'view', '--raw', '-o', 'json'))
            ca_data = broken_cfg['clusters'][0]['cluster'].get('certificate-authority-data', '')
            require(base64.b64decode(ca_data) == FRONT_PROXY_CA.read_bytes(), 'Unexpected CA mutation in admin-lab.conf')
            probe = subprocess.run(
                ['kubectl', '--kubeconfig=' + str(target), '--request-timeout=5s', 'get', 'nodes'],
                capture_output=True, text=True, timeout=10,
            )
            require(probe.returncode != 0, 'Expected admin-lab.conf to fail after mutation')
            require(
                native_control.digest(ADMIN_CONF) == s['admin_sha']
                and native_control.digest(native_control.CA) == s['ca_sha'],
                'System admin.conf or ca.crt changed during setup',
            )
        except BaseException:
            target.unlink(missing_ok=True)
            raise
        return

    if q == 'T37':
        ns_init(s, 'mem-lab')
        c = dict(
            name='nginx',
            image='nginx:1.27',
            resources={'requests': {'memory': '64Gi', 'cpu': '50m'}},
        )
        d = deploy('analytics', [c], 'mem-lab', 2, terminationGracePeriodSeconds=1)
        s['uid'] = uid(create(d))
        until(
            lambda: any(has_event('mem-lab', p, 'FailedScheduling') for p in _pods('mem-lab', 'analytics')),
            'FailedScheduling event for analytics',
        )
        return

    if q == 'T38':
        ns_init(s, 'gpu-lab')
        worker_name, _ = _ready_worker()
        k('label', 'nodes', '--all', 'hardware-')
        d = deploy(
            'inference',
            [container(cmd='sleep 7200')],
            'gpu-lab',
            2,
            nodeSelector={'hardware': 'gpu'},
            terminationGracePeriodSeconds=1,
        )
        s['uid'] = uid(create(d))
        s['worker_name'] = worker_name
        until(
            lambda: any(has_event('gpu-lab', p, 'FailedScheduling') for p in _pods('gpu-lab', 'inference')),
            'FailedScheduling event for inference',
        )
        return

    if q == 'T39':
        ns_init(s, 'db-lab')
        defaults = [
            sc['metadata']['name']
            for sc in get('sc')['items']
            if sc.get('metadata', {}).get('annotations', {}).get('storageclass.kubernetes.io/is-default-class') == 'true'
            or sc.get('metadata', {}).get('annotations', {}).get('storageclass.beta.kubernetes.io/is-default-class') == 'true'
        ]
        if defaults:
            default_sc = defaults[0]
        else:
            require(
                not get('sc/local-standard', optional=True) and not get('pv/db-local-pv', optional=True),
                'Existing local-standard or db-local-pv storage resources',
            )
            host = worker_hostname()
            path = '/var/local/cka-db-' + s['ns']['db-lab'][:8]
            seed = pod(
                'seed',
                'db-lab',
                [container(cmd='true', volumeMounts=[dict(name='disk', mountPath='/disk')])],
                nodeSelector={HOST: host},
                restartPolicy='Never',
                volumes=[dict(name='disk', hostPath=dict(path=path, type='DirectoryOrCreate'))],
            )
            create(seed)
            until(lambda: get('pod/seed', 'db-lab')['status'].get('phase') == 'Succeeded', 'local volume directory')
            k('-n', 'db-lab', 'delete', 'pod', 'seed', '--wait=true', '--timeout=30s')

            sc = resource(
                'StorageClass', 'local-standard', api='storage.k8s.io/v1',
                provisioner='kubernetes.io/no-provisioner',
                volumeBindingMode='WaitForFirstConsumer',
            )
            sc['metadata']['annotations'] = {'storageclass.kubernetes.io/is-default-class': 'true'}
            create(sc)

            affinity = {'required': {'nodeSelectorTerms': [{'matchExpressions': [{'key': HOST, 'operator': 'In', 'values': [host]}]}]}}
            pv = resource(
                'PersistentVolume', 'db-local-pv',
                spec=dict(
                    storageClassName='local-standard',
                    capacity={'storage': '1Gi'},
                    accessModes=['ReadWriteOnce'],
                    persistentVolumeReclaimPolicy='Retain',
                    local={'path': path},
                    nodeAffinity=affinity,
                ),
            )
            create(pv)
            until(lambda: get('pv/db-local-pv')['status'].get('phase') == 'Available', 'Available db-local-pv')
            default_sc = 'local-standard'

        create(resource(
            'PersistentVolumeClaim', 'db-data', 'db-lab',
            spec=dict(
                accessModes=['ReadWriteOnce'],
                storageClassName='nonexistent-fast',
                resources={'requests': {'storage': '64Mi'}},
            ),
        ))
        c = container(cmd='sleep 7200', volumeMounts=[dict(name='data', mountPath='/var/lib/db')])
        d = deploy(
            'db', [c], 'db-lab', 1,
            terminationGracePeriodSeconds=1,
            volumes=[dict(name='data', persistentVolumeClaim={'claimName': 'db-data'})],
        )
        s['uid'] = uid(create(d))
        s['default_sc'] = default_sc

        def _pvc_blocked():
            claim = get('pvc/db-data', 'db-lab')
            if claim.get('status', {}).get('phase') != 'Pending':
                return False
            return (
                any(has_event('db-lab', p, 'FailedScheduling') for p in _pods('db-lab', 'db'))
                or has_event('db-lab', claim, 'FailedBinding')
            )

        until(_pvc_blocked, 'Pending PVC and FailedScheduling/FailedBinding event')
        return

    if q == 'T40':
        ns_init(s, 'worker-lab')
        create(resource('ConfigMap', 'worker-cfg', 'worker-lab', data={'settings.conf': 'mode=active\n'}))
        cmd = [
            'sh', '-c',
            'test -s /etc/worker/app.conf && grep -q mode=active /etc/worker/app.conf '
            '&& exec sleep 7200 || { echo "ERROR: missing /etc/worker/app.conf" >&2; exit 1; }',
        ]
        c = dict(name='worker', image=BUSY, command=cmd, volumeMounts=[dict(name='cfg', mountPath='/etc/worker')])
        d = deploy(
            'queue-worker', [c], 'worker-lab', 2,
            terminationGracePeriodSeconds=1,
            volumes=[dict(name='cfg', configMap={'name': 'worker-cfg'})],
        )
        s['uid'] = uid(create(d))
        s['command'] = cmd
        until(
            lambda: any(
                cs.get('state', {}).get('waiting', {}).get('reason') == 'CrashLoopBackOff'
                for p in _pods('worker-lab', 'queue-worker')
                for cs in p.get('status', {}).get('containerStatuses', [])
            ),
            'queue-worker CrashLoopBackOff',
            180,
        )
        return

    if q == 'T41':
        ns_init(s, 'ci-audit')
        create(resource('ServiceAccount', 'runner', 'ci-audit'))
        cmd_str = (
            'while true; do '
            'code=$(curl -sk -o /tmp/resp -w \'%{http_code}\' '
            '--cacert /var/run/secrets/kubernetes.io/serviceaccount/ca.crt '
            '-H "Authorization: Bearer $(cat /var/run/secrets/kubernetes.io/serviceaccount/token)" '
            'https://kubernetes.default.svc/api/v1/namespaces/ci-audit/pods); '
            'echo "HTTP $code $(tr -d \'\\n\' </tmp/resp | cut -c1-160)"; '
            'sleep 4; done'
        )
        p = pod(
            'ci-runner',
            'ci-audit',
            [dict(name='runner', image='nginx:1.27', command=['sh', '-c', cmd_str])],
            serviceAccountName='runner',
            terminationGracePeriodSeconds=1,
        )
        s['pod_uid'] = uid(create(p))
        until(
            lambda: ready('ci-runner', 'ci-audit')
            and 'HTTP 403' in k('-n', 'ci-audit', 'logs', 'ci-runner', '--tail=10'),
            'ci-runner HTTP 403 logs',
            160,
        )
        return

    if q == 'T42':
        require(native_control.playground(), 'Use a new Killercoda two-node scenario on controlplane.')
        native_control.preflight(s)
        require(
            recovery.ssh('hostname', '-s') == 'node01'
            and recovery.ssh('systemctl', 'is-active', 'kubelet') == 'active',
            'Expected active stock node01 worker',
        )
        dropin = recovery.ssh(
            f'if test -f {DROPINS[0]}; then echo {DROPINS[0]}; '
            f'elif test -f {DROPINS[1]}; then echo {DROPINS[1]}; fi'
        )
        require(bool(dropin), 'Missing kubelet 10-kubeadm.conf drop-in on node01')
        recovery.ssh('test ! -e /root/cka-kubelet-dropin.orig && test ! -L /root/cka-kubelet-dropin.orig')
        orig = recovery.ssh('cat', dropin)
        require('--config=/var/lib/kubelet/config.yaml' in orig, 'Unexpected kubelet drop-in contents on node01')
        recovery.ssh('test -s /var/lib/kubelet/config.yaml && test ! -e /var/lib/kubelet/config.yml')
        s['dropin'] = dropin
        s['worker'] = get('node/node01')['metadata']['uid']
        recovery.ssh(f'cp -p {shlex.quote(dropin)} /root/cka-kubelet-dropin.orig')
        try:
            recovery.ssh(
                f"sed -i 's|--config=/var/lib/kubelet/config.yaml|--config=/var/lib/kubelet/config.yml|g' {shlex.quote(dropin)} "
                '&& systemctl daemon-reload && systemctl restart --no-block kubelet'
            )
            until(lambda: not recovery.up(), 'node01 to report NotReady', 140)
        except BaseException:
            recovery.ssh(
                f'if test -f /root/cka-kubelet-dropin.orig; then mv -f /root/cka-kubelet-dropin.orig {shlex.quote(dropin)}; fi; '
                'systemctl daemon-reload && systemctl restart --no-block kubelet'
            )
            raise
        s['lease'] = recovery.lease()
        create(pod('waiting', recovery.PROOF, nodeSelector={HOST: 'node01'}))
        return

    if q == 'T43':
        require(native_control.playground(), 'Use a new Killercoda two-node scenario on controlplane.')
        native_control.preflight(s)
        cm_file = native_control.MAN / 'kube-controller-manager.yaml'
        sch_file = native_control.MAN / 'kube-scheduler.yaml'
        require(
            cm_file.is_file() and not cm_file.is_symlink() and native_control.containers('kube-controller-manager'),
            'Original kube-controller-manager static Pod unavailable',
        )
        require(
            sch_file.is_file() and not sch_file.is_symlink() and native_control.containers('kube-scheduler'),
            'Original kube-scheduler static Pod unavailable',
        )
        cm_orig = cm_file.read_text()
        sch_orig = sch_file.read_text()
        old_flag = '--kubeconfig=/etc/kubernetes/controller-manager.conf'
        new_flag = '--kubeconfig=/etc/kubernetes/controller-manager.cfg'
        require(cm_orig.count(old_flag) == 1, 'Unexpected kube-controller-manager manifest')
        cm_new = cm_orig.replace(old_flag, new_flag)
        sch_new = re.sub(r'(?m)^(\s*-\s+)kube-scheduler(\s*)$', r'\1kube-schedular\2', sch_orig, count=1)
        require(sch_new != sch_orig and sch_new.count('kube-schedular') == 1, 'Unexpected kube-scheduler manifest')

        cm_hold = native_control.RESCUE / cm_file.name
        sch_hold = native_control.RESCUE / sch_file.name
        shutil.copy2(cm_file, cm_hold)
        shutil.copy2(sch_file, sch_hold)
        staged = native_control.RESCUE / 'staged'
        try:
            shutil.copy2(cm_file, staged)
            staged.write_text(cm_new)
            staged.replace(cm_file)

            shutil.copy2(sch_file, staged)
            staged.write_text(sch_new)
            staged.replace(sch_file)

            until(
                lambda: not native_control.containers('kube-controller-manager')
                and not native_control.containers('kube-scheduler'),
                'stopped kube-controller-manager and kube-scheduler',
                150,
            )
            create(deploy('orders', [container(cmd='sleep 7200')], recovery.PROOF, 2, terminationGracePeriodSeconds=1))
            time.sleep(3)
            require(not get('rs', recovery.PROOF)['items'], 'ReplicaSet already exists for orders')
        except BaseException:
            if cm_hold.exists():
                shutil.copy2(cm_hold, staged)
                staged.replace(cm_file)
            if sch_hold.exists():
                shutil.copy2(sch_hold, staged)
                staged.replace(sch_file)
            raise
        return

    raise RuntimeError('Unknown troubleshooting recipe ' + q)


def check(q, s):
    if q == 'T36':
        if not native_control.playground() or not recovery.health(s):
            return False
        if native_control.digest(ADMIN_CONF) != s['admin_sha'] or native_control.digest(native_control.CA) != s['ca_sha']:
            return False
        target = HOME / 'admin-lab.conf'
        if not target.is_file() or target.is_symlink():
            return False
        cfg = json.loads(k('--kubeconfig=' + str(target), 'config', 'view', '--raw', '-o', 'json'))
        clusters = cfg.get('clusters', [])
        if len(clusters) != 1:
            return False
        cluster = clusters[0].get('cluster', {})
        if cluster.get('insecure-skip-tls-verify'):
            return False
        expected_fp = _cert_sha256(native_control.CA.read_bytes())
        if not expected_fp:
            return False
        ca_data = cluster.get('certificate-authority-data')
        ca_path = cluster.get('certificate-authority')
        if ca_data:
            try:
                ca_bytes = base64.b64decode(ca_data, validate=True)
            except Exception:
                return False
            if _cert_sha256(ca_bytes) != expected_fp:
                return False
        elif ca_path:
            p = Path(ca_path)
            if not p.is_file() or _cert_sha256(p.read_bytes()) != expected_fp:
                return False
        else:
            return False
        if k('--kubeconfig=' + str(target), 'config', 'current-context') != s['context']:
            return False
        nodes = json.loads(k('--kubeconfig=' + str(target), 'get', 'nodes', '-o', 'json'))
        return len(nodes.get('items', [])) >= 2

    if q == 'T37':
        d = get('deploy/analytics', 'mem-lab')
        if uid(d) != s['uid'] or not rolled('analytics', 'mem-lab', 2):
            return False
        cs = d['spec']['template']['spec']['containers']
        if len(cs) != 1 or cs[0].get('image') != 'nginx:1.27':
            return False
        mib = _mem_mib(cs[0].get('resources', {}).get('requests', {}).get('memory'))
        return mib is not None and 1.0 <= mib <= 256.0

    if q == 'T38':
        d = get('deploy/inference', 'gpu-lab')
        if uid(d) != s['uid']:
            return False
        if d['spec']['template']['spec'].get('nodeSelector') != {'hardware': 'gpu'}:
            return False
        if get('node/' + s['worker_name']).get('metadata', {}).get('labels', {}).get('hardware') != 'gpu':
            return False
        if not rolled('inference', 'gpu-lab', 2):
            return False
        active = [p for p in _pods('gpu-lab', 'inference') if not p['metadata'].get('deletionTimestamp')]
        return len(active) == 2 and all(p.get('spec', {}).get('nodeName') == s['worker_name'] for p in active)

    if q == 'T39':
        d = get('deploy/db', 'db-lab')
        if uid(d) != s['uid']:
            return False
        claim = get('pvc/db-data', 'db-lab')
        if claim.get('status', {}).get('phase') != 'Bound':
            return False
        if claim.get('spec', {}).get('storageClassName') != s['default_sc']:
            return False
        spec = d['spec']['template']['spec']
        vols = {v['name']: v for v in spec.get('volumes', [])}
        mounts = [m for ct in spec.get('containers', []) for m in ct.get('volumeMounts', [])]
        if not any(
            m.get('mountPath') == '/var/lib/db'
            and vols.get(m.get('name'), {}).get('persistentVolumeClaim', {}).get('claimName') == 'db-data'
            for m in mounts
        ):
            return False
        return rolled('db', 'db-lab', 1)

    if q == 'T40':
        d = get('deploy/queue-worker', 'worker-lab')
        if uid(d) != s['uid']:
            return False
        cs = d['spec']['template']['spec']['containers']
        if len(cs) != 1 or cs[0].get('command') != s['command'] or cs[0].get('image') != BUSY:
            return False
        return rolled('queue-worker', 'worker-lab', 2)

    if q == 'T41':
        p = get('pod/ci-runner', 'ci-audit')
        if uid(p) != s['pod_uid'] or not ready('ci-runner', 'ci-audit'):
            return False
        actor = 'system:serviceaccount:ci-audit:runner'
        if (_can_i('list', 'pods', 'ci-audit', actor) != 'yes'
                or _can_i('delete', 'pods', 'ci-audit', actor) != 'no'
                or _can_i('get', 'secrets', 'ci-audit', actor) != 'no'
                or _can_i('list', 'pods', 'default', actor) != 'no'):
            return False
        for crb in get('clusterrolebindings')['items']:
            for subj in crb.get('subjects') or []:
                if (subj.get('kind') == 'ServiceAccount'
                        and subj.get('name') == 'runner'
                        and subj.get('namespace') == 'ci-audit'):
                    return False
        matched_rbs = [
            rb for rb in get('rolebindings', 'ci-audit')['items']
            if any(
                subj.get('kind') == 'ServiceAccount'
                and subj.get('name') == 'runner'
                and subj.get('namespace', 'ci-audit') == 'ci-audit'
                for subj in (rb.get('subjects') or [])
            )
        ]
        if not matched_rbs:
            return False
        for rb in matched_rbs:
            ref = rb.get('roleRef', {})
            if ref.get('kind') != 'Role':
                return False
            role = get('role/' + ref['name'], 'ci-audit')
            for rule in role.get('rules') or []:
                groups = rule.get('apiGroups') or []
                resources = rule.get('resources') or []
                verbs = rule.get('verbs') or []
                if '*' in groups or '*' in resources or '*' in verbs or 'secrets' in resources:
                    return False
                if groups != [''] or set(resources) != {'pods'} or not set(verbs) <= {'get', 'list', 'watch'}:
                    return False
        for attempt in range(3):
            if 'HTTP 200' in k('-n', 'ci-audit', 'logs', 'ci-runner', '--tail=5'):
                return True
            if attempt < 2:
                time.sleep(3)
        return False

    if q == 'T42':
        if not native_control.playground() or not recovery.health(s):
            return False
        if recovery.ssh('hostname', '-s') != 'node01':
            return False
        if get('node/node01')['metadata']['uid'] != s['worker']:
            return False
        if not recovery.up() or recovery.lease() <= s['lease']:
            return False
        if not ready('waiting', recovery.PROOF) or get('pod/waiting', recovery.PROOF)['spec'].get('nodeName') != 'node01':
            return False
        if recovery.ssh('systemctl', 'is-active', 'kubelet') != 'active':
            return False
        pid = recovery.ssh('systemctl', 'show', '-p', 'MainPID', '--value', 'kubelet').strip()
        if not pid.isdigit() or int(pid) <= 0:
            return False
        cmdline = recovery.ssh(f'tr "\\0" "\\n" < /proc/{pid}/cmdline')
        args = cmdline.splitlines()
        cfg_path = None
        for idx, arg in enumerate(args):
            if arg.startswith('--config='):
                cfg_path = arg.split('=', 1)[1]
                break
            if arg == '--config' and idx + 1 < len(args):
                cfg_path = args[idx + 1]
                break
        if not cfg_path:
            return False
        return recovery.ssh(f'test -s {shlex.quote(cfg_path)} && echo OK') == 'OK'

    if q == 'T43':
        if not native_control.playground() or not recovery.health(s):
            return False
        if not native_control.containers('kube-controller-manager') or not native_control.containers('kube-scheduler'):
            return False
        if not (_http_ok('https://127.0.0.1:10257/healthz') and _http_ok('https://127.0.0.1:10259/healthz')):
            return False
        return rolled('orders', recovery.PROOF, 2)

    return False

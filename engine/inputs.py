"""Inputs that must exist before a fresh attempt can be advertised as ready.

Paths are relative to the student's home unless absolute. Learner outputs and
files inside nested nodes are deliberately excluded from this host-side check.
"""

FILES = {}
DIRECTORIES = {}


def need(ids, *files):
    for q in ids.split():
        FILES.setdefault(q, []).extend(files)


need('B1','network/cilium.tgz','network/values.yaml')
need('F12','nodes.top','pods.top')
need('W28','queue.yaml')
need('W29','health.yaml')
need('T34','cka-recovery/config.yaml')
need('T35','cka-recovery/kube-apiserver.yaml')
need('S14','worker.txt','value.txt')
need('T32', 'relay-before.uid', 'relay-before.log')
need('S11', 'disk.txt')
need('W2', 'token')
need('D20', 'scheduler.yaml', 'deployment.yaml')
need('A31', 'access/client.key', 'access/client.crt', 'access/endpoint')
need('A32', 'cluster.yaml')
need('T17', 'lab.conf', '/etc/kubernetes/admin.conf')
need('T19', 'cka-recovery/client.txt')
need('T26', 'cka-recovery/invoice.uid')
need('T5 T6 T7 T12 T20 T21 T22 T26', '/var/backups/cka/before.db')
need('T20', '/var/backups/cka/second.db', '/var/backups/cka/trusted.sha256')
need('T21', '/var/lib/etcd-may/member/snap/db')
need('T27', '/var/backups/cka/offline.db', '/var/backups/cka/offline.sha256')
need('L6b', 'events.txt', 'calico-node.yaml')
need('L10a', 'reports.yaml')
need('L12b', 'queue.yaml')
need('L17a', 'widget.yaml')
need('L18a L18b', 'chart/Chart.yaml', 'chart/values.yaml', 'chart/templates/server.yaml')
need('L18b', 'chart/templates/crd.yaml')
need('L20b', 'rejected.yaml')
need('L22a', 'pki/ca.crt', 'pki/ca.key', 'pki/server.crt', 'pki/server.key', 'pki/server.csr')
need('L23a', 'base/web.yaml', 'base/kustomization.yaml', 'west/kustomization.yaml')
need('L32b', 'bootstrap.txt', 'values.yaml')
need('L39b', 'tls.crt', 'tls.key')
need('P2 m4', 'cka-mock/argo-cd-10.20.12.tgz')
need('P4 P5 P11 P17 P18 P19 P22 P23 m5', 'cka-mock/05/base/web.yaml', 'cka-mock/05/base/kustomization.yaml')
need('P5 P11', 'cka-mock/05/overlays/prod/kustomization.yaml')
need('P11', 'cka-mock/05/overlays/prod/web-patch.yaml')
need('P18', 'cka-mock/05/west/service.yaml', 'cka-mock/05/west/env.yaml')
need('P19', 'cka-mock/05/west/kustomization.yaml')
need('P22', 'cka-mock/05/overlays/miss/kustomization.yaml', 'cka-mock/05/overlays/miss/web-patch.yaml')
need('B8 P1 P3 P8 P15 P16 P20 P21 X11a q16 q17 q18 q19 q20',
     'cka-mock/release/agent/Chart.yaml', 'cka-mock/release/agent/templates/deploy.yaml',
     'cka-mock/release/agent/values.yaml', 'cka-mock/release/lab.yaml')
need('P20 P21', 'cka-mock/release/bad/Chart.yaml', 'cka-mock/release/bad/templates/deploy.yaml')
need('q19', 'cka-mock/release/drill/base/app.yaml', 'cka-mock/release/drill/base/kustomization.yaml')
need('T43', 'cka-recovery/kube-controller-manager.yaml', 'cka-recovery/kube-scheduler.yaml')
need('T36', 'admin-lab.conf')
need('N33', 'netpol-options/policy-a.yaml', 'netpol-options/policy-b.yaml', 'netpol-options/policy-c.yaml')
need('A37', 'cri-dockerd.deb')
DIRECTORIES['P13'] = 'cka-mock/release'
for key in ('T4', 'T23', 'm2'):
    DIRECTORIES[key] = '/var/backups/cka'


def required(q, mode, single=True):
    if mode == 'decision':
        return []
    # In set 4 the student has to create these files during q18.
    files = list(FILES.get(q, ()))
    if q == 'q19' and not single:
        files = [f for f in files if '/drill/' not in f]
    if q == 'P6':
        import books
        files.extend(str(books.DEST / f) for f in books.FILES)
    if mode == 'gateway':
        files.append('gateway.txt')
    if mode == 'kind':
        files.extend(('fault/env', 'fault/config', 'fault/bin/kubectl', 'fault/flannel.yaml'))
    return files


def validate(q, mode, home, single=True):
    if mode == 'decision':
        return
    if q in DIRECTORIES and not (home / DIRECTORIES[q]).is_dir():
        raise RuntimeError(f'{q} missing starter directory {home / DIRECTORIES[q]}')
    for name in required(q, mode, single):
        path = home / name
        if not path.is_file() or not path.stat().st_size:
            raise RuntimeError(f'{q} missing or empty starter file {path}')

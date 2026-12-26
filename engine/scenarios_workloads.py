"""Workload, scheduling, priority, resource sizing and static Pod exercises."""
import hashlib
import json
import re
import shlex
import shutil
import subprocess
from exam import get, k
from workloads import (BUSY, container, create, deploy, ns_init, pod, ready,
                       require, resource, rolled, until)
from evidence import uid, worker_hostname
import native_control
import recovery

IDS = ['D24', 'D25', 'D26', 'W36', 'W37', 'W38', 'W39', 'W40']
HOST = 'kubernetes.io/hostname'
CONTROL = 'node-role.kubernetes.io/control-plane'


def to_millicores(value):
    text = str(value).strip()
    if not text:
        raise ValueError('Empty CPU quantity')
    if text.endswith('m'):
        return float(text[:-1])
    if text.endswith('n'):
        return float(text[:-1]) / 1_000_000.0
    if text.endswith('u'):
        return float(text[:-1]) / 1_000.0
    if text.endswith('k'):
        return float(text[:-1]) * 1_000_000.0
    return float(text) * 1000.0


def to_mebibytes(value):
    text = str(value).strip()
    if not text:
        raise ValueError('Empty memory quantity')
    mib = 1024.0 ** 2
    binary = {
        'Ki': 1024.0,
        'Mi': mib,
        'Gi': 1024.0 ** 3,
        'Ti': 1024.0 ** 4,
        'Pi': 1024.0 ** 5,
    }
    decimal = {
        'K': 1000.0,
        'k': 1000.0,
        'M': 1000.0 ** 2,
        'G': 1000.0 ** 3,
        'T': 1000.0 ** 4,
        'P': 1000.0 ** 5,
    }
    for suffix, scale in binary.items():
        if text.endswith(suffix):
            return float(text[:-len(suffix)]) * scale / mib
    for suffix, scale in decimal.items():
        if text.endswith(suffix):
            return float(text[:-len(suffix)]) * scale / mib
    return float(text) / mib


def approx_eq(a, b, tol=1e-3):
    return abs(a - b) <= tol


def find_ready_worker():
    host = worker_hostname()
    for node in get('nodes')['items']:
        labels = node['metadata'].get('labels', {})
        if (CONTROL in labels or node['spec'].get('unschedulable')
                or labels.get(HOST) != host):
            continue
        if any(c.get('type') == 'Ready' and c.get('status') == 'True'
               for c in node.get('status', {}).get('conditions', [])):
            return node['metadata']['name'], host, node
    raise RuntimeError('Ready worker node not found')


def parse_static_pod_path(cfg_raw):
    for line in cfg_raw.splitlines():
        m = re.match(r'^\s*staticPodPath:\s*(.+?)\s*$', line)
        if m:
            val = m.group(1).split('#', 1)[0].strip().strip('\'"')
            if val:
                return val
    return ''


def setup(q, s):
    if q == 'D24':
        require(not get('priorityclass/high-priority', optional=True),
                'PriorityClass high-priority already exists')
        for pc_name, pc_val in (('batch-low', 1000), ('frontend-high', 1000000)):
            if not get('priorityclass/' + pc_name, optional=True):
                create(resource('PriorityClass', pc_name, api='scheduling.k8s.io/v1',
                                value=pc_val, globalDefault=False,
                                description='Lab priority class ' + pc_name))
        pcs = [pc for pc in get('priorityclass')['items']
               if not pc['metadata']['name'].startswith('system-')]
        require(pcs, 'No user-defined PriorityClasses found')
        s['target'] = max(pc['value'] for pc in pcs) - 1
        ns_init(s, 'priority-lab')
        s['uid'] = uid(create(deploy('report-generator', [container()], 'priority-lab', 1)))
        until(lambda: rolled('report-generator', 'priority-lab', 1), 'report-generator rollout')
    elif q == 'D25':
        worker_name, host, node = find_ready_worker()
        alloc = node['status']['allocatable']
        s['worker_name'] = worker_name
        s['host'] = host
        s['alloc_cpu_m'] = to_millicores(alloc['cpu'])
        s['alloc_mem_mi'] = to_mebibytes(alloc['memory'])
        ns_init(s, 'sizing')
        init_c = container('fetch-assets', 'echo ready')
        web_c = dict(name='web', image='nginx:1.27')
        d = deploy('wordpress', [web_c], 'sizing', 3,
                   nodeSelector={HOST: host}, initContainers=[init_c])
        s['uid'] = uid(create(d))
        until(lambda: rolled('wordpress', 'sizing', 3), 'wordpress rollout')
    elif q == 'D26':
        worker_name, host, node = find_ready_worker()
        require(not any(t.get('key') == 'workload' and t.get('effect') == 'NoSchedule'
                        for t in node['spec'].get('taints', [])),
                'Worker already has workload:NoSchedule taint')
        s['worker_name'] = worker_name
        s['host'] = host
        ns_init(s, 'dedicated')
    elif q == 'W36':
        ns_init(s, 'batch-ops')
    elif q == 'W37':
        ns_init(s, 'init-lab')
    elif q == 'W38':
        native_control.preflight(s)
        try:
            require(recovery.ssh('hostname', '-s') == 'node01',
                    'Expected the stock node01 worker')
            require(recovery.ssh('systemctl', 'is-active', 'kubelet') == 'active',
                    'Expected active kubelet on node01')
            cfg_raw = recovery.ssh('cat', '/var/lib/kubelet/config.yaml')
            static_path = parse_static_pod_path(cfg_raw)
            require(static_path and static_path.startswith('/'),
                    'Missing staticPodPath in node01 kubelet config')
            s['static_path'] = static_path
            s['kubelet_cfg_sha'] = hashlib.sha256(cfg_raw.encode()).hexdigest()
            existing = recovery.ssh(
                'sh', '-c', f'ls -A {shlex.quote(static_path)} 2>/dev/null || true')
            require('node-agent' not in existing, 'Existing node-agent manifest on node01')
            ns_init(s, 'edge-node')
        except BaseException:
            if native_control.RESCUE.is_dir():
                shutil.rmtree(native_control.RESCUE, ignore_errors=True)
            to_del = ['cka-proof'] + (['edge-node'] if 'edge-node' in s.get('ns', {}) else [])
            subprocess.run(
                ['kubectl', 'delete', 'ns', *to_del, '--ignore-not-found', '--wait=false'],
                capture_output=True, timeout=15)
            raise
    elif q == 'W39':
        ns_init(s, 'limits-lab')
    elif q == 'W40':
        ns_init(s, 'hardened')
        c = container(
            'api-server',
            'mkdir -p /tmp/www && echo ok > /tmp/www/index.html && exec httpd -f -p 8080 -h /tmp/www',
            ports=[dict(containerPort=8080)],
        )
        s['uid'] = uid(create(deploy('api-server', [c], 'hardened', 1)))
        until(lambda: rolled('api-server', 'hardened', 1), 'api-server rollout')
    else:
        raise ValueError('Unknown workload scenario ' + q)


def check(q, s):
    if q == 'D24':
        pc = get('priorityclass/high-priority', optional=True)
        if not pc or pc.get('value') != s['target'] or pc.get('globalDefault') is True:
            return False
        d = get('deploy/report-generator', 'priority-lab')
        if (uid(d) != s['uid']
                or d['spec']['template']['spec'].get('priorityClassName') != 'high-priority'):
            return False
        if not rolled('report-generator', 'priority-lab', 1):
            return False
        rs_uids = {uid(rs) for rs in get('rs', 'priority-lab')['items']
                   if any(o.get('uid') == s['uid'] for o in rs['metadata'].get('ownerReferences', []))}
        active = [p for p in get('pods', 'priority-lab')['items']
                  if not p['metadata'].get('deletionTimestamp')
                  and any(o.get('uid') in rs_uids for o in p['metadata'].get('ownerReferences', []))]
        return (len(active) == 1
                and active[0]['spec'].get('priority') == s['target']
                and ready(active[0]['metadata']['name'], 'priority-lab'))

    if q == 'D25':
        d = get('deploy/wordpress', 'sizing')
        if uid(d) != s['uid'] or not rolled('wordpress', 'sizing', 3):
            return False
        pspec = d['spec']['template']['spec']
        if pspec.get('nodeSelector', {}).get(HOST) != s['host']:
            return False
        init_c = next(c for c in pspec.get('initContainers', []) if c['name'] == 'fetch-assets')
        web_c = next(c for c in pspec.get('containers', []) if c['name'] == 'web')
        if init_c.get('image') != BUSY or web_c.get('image') != 'nginx:1.27':
            return False
        cpus, mems = [], []
        for c in (init_c, web_c):
            res = c.get('resources', {})
            req = res.get('requests', {})
            lim = res.get('limits', {})
            if not ({'cpu', 'memory'} <= set(req) and {'cpu', 'memory'} <= set(lim)):
                return False
            cpus.extend([to_millicores(req['cpu']), to_millicores(lim['cpu'])])
            mems.extend([to_mebibytes(req['memory']), to_mebibytes(lim['memory'])])
        if any(not approx_eq(v, cpus[0]) for v in cpus) or any(not approx_eq(v, mems[0]) for v in mems):
            return False
        return (0.10 * s['alloc_cpu_m'] <= cpus[0] <= 0.33 * s['alloc_cpu_m']
                and 0.10 * s['alloc_mem_mi'] <= mems[0] <= 0.33 * s['alloc_mem_mi'])

    if q == 'D26':
        node = get('node/' + s['worker_name'])
        taints = node['spec'].get('taints', [])
        if not any(t.get('key') == 'workload' and t.get('value') == 'gpu'
                   and t.get('effect') == 'NoSchedule' for t in taints):
            return False
        p = get('pod/gpu-worker', 'dedicated')
        pspec = p['spec']
        if pspec.get('nodeName') != s['worker_name']:
            return False
        if pspec.get('nodeSelector', {}).get(HOST) != s['host']:
            return False
        if not any(t.get('key') == 'workload'
                   and t.get('operator', 'Equal') == 'Equal'
                   and t.get('value') == 'gpu'
                   and t.get('effect') == 'NoSchedule'
                   for t in pspec.get('tolerations', [])):
            return False
        if not any(c['name'] == 'gpu-worker' and c['image'] == 'nginx:1.27'
                   for c in pspec.get('containers', [])):
            return False
        return ready('gpu-worker', 'dedicated')

    if q == 'W36':
        cj = get('cronjob/nightly-audit', 'batch-ops')
        spec = cj['spec']
        if (spec.get('schedule') != '*/15 * * * *'
                or spec.get('concurrencyPolicy') != 'Forbid'
                or spec.get('successfulJobsHistoryLimit') != 3
                or spec.get('failedJobsHistoryLimit') != 1
                or spec.get('startingDeadlineSeconds') != 60
                or spec.get('suspend') is True):
            return False
        j_spec = spec['jobTemplate']['spec']
        if j_spec.get('activeDeadlineSeconds') != 30:
            return False
        p_spec = j_spec['template']['spec']
        if p_spec.get('restartPolicy') not in ('OnFailure', 'Never'):
            return False
        cs = p_spec.get('containers', [])
        if len(cs) != 1 or cs[0]['name'] != 'audit' or cs[0]['image'] != BUSY:
            return False
        j = get('job/nightly-audit-test', 'batch-ops')
        if j.get('status', {}).get('succeeded') != 1:
            return False
        if j['spec'].get('activeDeadlineSeconds') != 30:
            return False
        if not any(c['name'] == 'audit' and c['image'] == BUSY
                   for c in j['spec']['template']['spec'].get('containers', [])):
            return False
        return 'audit-complete' in k('-n', 'batch-ops', 'logs', 'job/nightly-audit-test').splitlines()

    if q == 'W37':
        p = get('pod/portal', 'init-lab')
        spec = p['spec']
        prep = next(c for c in spec.get('initContainers', []) if c['name'] == 'prepare')
        web = next(c for c in spec.get('containers', []) if c['name'] == 'web')
        if prep.get('image') != BUSY or prep.get('restartPolicy'):
            return False
        if web.get('image') != 'nginx:1.27':
            return False
        if not any(pt.get('containerPort') == 80 for pt in web.get('ports', [])):
            return False
        vols = {v['name']: v for v in spec.get('volumes', [])}
        if 'web-content' not in vols or 'emptyDir' not in vols['web-content']:
            return False
        if not any(m['name'] == 'web-content' and not m.get('readOnly') and not m.get('subPath')
                   for m in prep.get('volumeMounts', [])):
            return False
        if not any(m['name'] == 'web-content'
                   and m.get('mountPath') == '/usr/share/nginx/html'
                   and not m.get('subPath')
                   for m in web.get('volumeMounts', [])):
            return False
        if not ready('portal', 'init-lab'):
            return False
        return k('-n', 'init-lab', 'exec', 'portal', '-c', 'web', '--',
                 'cat', '/usr/share/nginx/html/index.html') == '<h1>Ready</h1>'

    if q == 'W38':
        require(native_control.playground() and recovery.health(s),
                'Return to the original two-node training lab')
        require(recovery.ssh('hostname', '-s') == 'node01', 'Expected node01 over SSH')
        cfg_raw = recovery.ssh('cat', '/var/lib/kubelet/config.yaml')
        if hashlib.sha256(cfg_raw.encode()).hexdigest() != s['kubelet_cfg_sha']:
            return False
        static_path = parse_static_pod_path(cfg_raw)
        files_out = recovery.ssh(
            'sh', '-c',
            f'find {shlex.quote(static_path)} -maxdepth 1 -type f '
            '\\( -name "*.yaml" -o -name "*.yml" \\) 2>/dev/null || true')
        manifest_ok = False
        for path in files_out.splitlines():
            path = path.strip()
            if not path:
                continue
            body = recovery.ssh('cat', path)
            try:
                obj = json.loads(k('create', '--dry-run=client', '--validate=false',
                                   '-f', '-', '-o', 'json', data=body))
                if (obj.get('kind') == 'Pod'
                        and obj.get('metadata', {}).get('name') == 'node-agent'
                        and obj.get('metadata', {}).get('namespace', 'default') == 'edge-node'
                        and any(c.get('image') == BUSY
                                for c in obj.get('spec', {}).get('containers', []))):
                    manifest_ok = True
                    break
            except RuntimeError:
                if re.search(r'(?m)^\s*name:\s*["\']?node-agent["\']?\s*$', body) and BUSY in body:
                    manifest_ok = True
                    break
        if not manifest_ok:
            return False
        p = get('pod/node-agent-node01', 'edge-node')
        if 'kubernetes.io/config.mirror' not in p['metadata'].get('annotations', {}):
            return False
        if p['spec'].get('nodeName') != 'node01':
            return False
        if not any(c.get('image') == BUSY for c in p['spec'].get('containers', [])):
            return False
        return ready('node-agent-node01', 'edge-node')

    if q == 'W39':
        lr = get('limitrange/container-limits', 'limits-lab')
        limits = lr['spec']['limits']
        if len(limits) != 1 or limits[0].get('type') != 'Container':
            return False
        lim = limits[0]

        def res_eq(block, cpu_m, mem_mi):
            return (approx_eq(to_millicores(block['cpu']), cpu_m)
                    and approx_eq(to_mebibytes(block['memory']), mem_mi))

        if not (res_eq(lim['defaultRequest'], 100.0, 128.0)
                and res_eq(lim['default'], 250.0, 256.0)
                and res_eq(lim['max'], 500.0, 512.0)):
            return False
        cm = get('cm/app-config-v1', 'limits-lab')
        if cm.get('immutable') is not True or cm.get('data', {}).get('MODE') != 'prod':
            return False
        p = get('pod/worker', 'limits-lab')
        cs = p['spec']['containers']
        if len(cs) != 1 or cs[0]['image'] != BUSY:
            return False
        c = cs[0]
        res = c.get('resources', {})
        if not (res_eq(res.get('requests', {}), 100.0, 128.0)
                and res_eq(res.get('limits', {}), 250.0, 256.0)):
            return False
        mount = next(m for m in c.get('volumeMounts', [])
                     if m.get('mountPath') == '/etc/config' and not m.get('subPath'))
        vol = next(v for v in p['spec'].get('volumes', []) if v['name'] == mount['name'])
        if vol.get('configMap', {}).get('name') != 'app-config-v1':
            return False
        if not ready('worker', 'limits-lab'):
            return False
        return k('-n', 'limits-lab', 'exec', 'worker', '--', 'cat', '/etc/config/MODE') == 'prod'

    if q == 'W40':
        d = get('deploy/api-server', 'hardened')
        if uid(d) != s['uid'] or not rolled('api-server', 'hardened', 1):
            return False
        pspec = d['spec']['template']['spec']
        if (pspec.get('automountServiceAccountToken') is not False
                or pspec.get('terminationGracePeriodSeconds') != 45):
            return False
        cs = pspec.get('containers', [])
        if len(cs) != 1 or cs[0]['image'] != BUSY:
            return False
        c = cs[0]
        psc = pspec.get('securityContext', {})
        csc = c.get('securityContext', {})
        eff_non_root = (csc['runAsNonRoot'] if csc.get('runAsNonRoot') is not None
                        else psc.get('runAsNonRoot'))
        eff_user = (csc['runAsUser'] if csc.get('runAsUser') is not None
                    else psc.get('runAsUser'))
        if (eff_non_root is not True
                or eff_user != 1000
                or csc.get('readOnlyRootFilesystem') is not True
                or csc.get('allowPrivilegeEscalation') is not False
                or 'ALL' not in csc.get('capabilities', {}).get('drop', [])):
            return False
        mount = next(m for m in c.get('volumeMounts', [])
                     if m.get('mountPath') == '/tmp' and not m.get('readOnly') and not m.get('subPath'))
        vol = next(v for v in pspec.get('volumes', []) if v['name'] == mount['name'])
        if 'emptyDir' not in vol:
            return False
        hook = c.get('lifecycle', {}).get('preStop', {}).get('exec', {}).get('command', [])
        prestop_ok = (
            (len(hook) == 2 and hook[0].endswith('sleep') and hook[1] in ('5', '5s'))
            or (len(hook) >= 3 and hook[0].endswith('sh') and hook[1] == '-c'
                and bool(re.search(r'\bsleep\s+5s?\b', hook[2])))
        )
        if not prestop_ok:
            return False
        return k('-n', 'hardened', 'exec', 'deploy/api-server', '--', 'id', '-u') == '1000'

    return False

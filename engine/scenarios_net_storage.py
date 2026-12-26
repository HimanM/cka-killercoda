"""Networking, TLS, StorageClass, and Ingress-to-Gateway migration labs."""
import hashlib
import re
import socket
import subprocess
import tempfile
import time
from pathlib import Path

from evidence import answer, uid
from exam import HOME, call, get, k, save
from workloads import (
    container,
    create,
    denied,
    deploy,
    ns_init,
    pod,
    ready,
    request,
    require,
    resource,
    rolled,
    server,
    service,
    until,
)

IDS = ['N31', 'N32', 'N33', 'N34', 'S18']

V1_DEFAULT_SC = 'storageclass.kubernetes.io/is-default-class'
BETA_DEFAULT_SC = 'storageclass.beta.kubernetes.io/is-default-class'


def _is_default_sc(sc):
    ann = sc.get('metadata', {}).get('annotations') or {}
    return ann.get(V1_DEFAULT_SC) == 'true' or ann.get(BETA_DEFAULT_SC) == 'true'


def _gw_frontend(ns, gw_name):
    import gateway

    items = get('svc', gateway.EG)['items']
    return next(
        o['metadata']['name']
        for o in items
        if o['metadata'].get('labels', {}).get('gateway.envoyproxy.io/owning-gateway-namespace') == ns
        and o['metadata'].get('labels', {}).get('gateway.envoyproxy.io/owning-gateway-name') == gw_name
    )


def _gw_condition(o, cond_type, parent_name, ctrl):
    status = o.get('status', {})
    cs = [
        c
        for p in status.get('parents', [])
        if p.get('controllerName') == ctrl
        and p.get('parentRef', {}).get('name') == parent_name
        and p.get('parentRef', {}).get('namespace', 'shop-mig') == 'shop-mig'
        for c in p.get('conditions', [])
    ]
    return any(
        c.get('type') == cond_type
        and c.get('status') == 'True'
        and c.get('observedGeneration') == o['metadata']['generation']
        for c in cs
    )


def _g9_probe(svc_name, host, path='/'):
    import gateway

    for attempt in range(3):
        if attempt:
            time.sleep(2)
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 0))
            port = sock.getsockname()[1]
        proc = subprocess.Popen(
            ['kubectl', '-n', gateway.EG, 'port-forward', 'svc/' + svc_name, f'{port}:443'],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        try:
            for _ in range(25):
                if proc.poll() is not None:
                    raise RuntimeError('Proxy unavailable')
                try:
                    with socket.create_connection(('127.0.0.1', port), 0.3):
                        break
                except OSError:
                    time.sleep(0.15)
            return call(
                'curl', '--noproxy', '*', '--max-time', '5', '-fsS',
                '--resolve', f'{host}:{port}:127.0.0.1',
                '--cacert', str(HOME / 'shop-tls.crt'),
                f'https://{host}:{port}{path}',
            )
        except (RuntimeError, subprocess.TimeoutExpired):
            if attempt == 2:
                raise
        finally:
            proc.terminate()
            proc.wait(timeout=3)


def g9_setup(s):
    import gateway

    require(not get('ns/shop-mig', optional=True), 'Use a fresh lab. Namespace shop-mig already exists.')
    gateway.install()
    ns_init(s, 'shop-mig')
    save(
        HOME / 'gateway.txt',
        'Gateway shop-mig/shop-gateway   Class cka-eg\n'
        'Route shop-mig/shop-route   Host shop.example.com\n'
        'Backend Service web:80   TLS Secret shop-tls\n'
        'Proxy namespace envoy-gateway-system\n',
    )
    create(resource('GatewayClass', 'cka-eg', api=gateway.API, spec=dict(controllerName=gateway.CTRL)))
    until(lambda: gateway.condition(get('gatewayclass/cka-eg'), 'Accepted'), 'accepted GatewayClass')
    create(pod('web', 'shop-mig', [server('web', 80)]))
    create(service('web', 'shop-mig', 80, 80))
    until(lambda: ready('web', 'shop-mig'), 'backend web')
    gateway.cert('shop-mig', 'shop-tls', 'shop.example.com', True)
    ing = resource(
        'Ingress', 'shop', 'shop-mig', 'networking.k8s.io/v1',
        spec=dict(
            tls=[dict(hosts=['shop.example.com'], secretName='shop-tls')],
            rules=[dict(
                host='shop.example.com',
                http=dict(paths=[
                    dict(path='/', pathType='Prefix', backend=dict(service=dict(name='web', port=dict(number=80)))),
                    dict(path='/api', pathType='Prefix', backend=dict(service=dict(name='web', port=dict(number=80)))),
                ]),
            )],
        ),
    )
    s['ingress_uid'] = uid(create(ing))


def g9_check(s):
    import gateway

    gc = get('gatewayclass/cka-eg', optional=True)
    if not gc or gc.get('spec', {}).get('controllerName') != gateway.CTRL or not gateway.condition(gc, 'Accepted'):
        return False
    ing = get('ingress/shop', 'shop-mig', optional=True)
    if not ing or uid(ing) != s['ingress_uid']:
        return False
    gw = get('gateway/shop-gateway', 'shop-mig', optional=True)
    if not gw or gw.get('spec', {}).get('gatewayClassName') != 'cka-eg' or not gateway.condition(gw, 'Programmed'):
        return False
    https_l = next(
        (
            l for l in gw.get('spec', {}).get('listeners', [])
            if l.get('name') == 'https'
            and l.get('protocol') == 'HTTPS'
            and l.get('port') == 443
            and l.get('hostname') == 'shop.example.com'
        ),
        None,
    )
    if not https_l:
        return False
    tls = https_l.get('tls') or {}
    if tls.get('mode', 'Terminate') != 'Terminate':
        return False
    if not any(
        r.get('name') == 'shop-tls'
        and r.get('kind', 'Secret') == 'Secret'
        and r.get('group', '') == ''
        and r.get('namespace', 'shop-mig') == 'shop-mig'
        for r in (tls.get('certificateRefs') or [])
    ):
        return False
    route = get('httproute/shop-route', 'shop-mig', optional=True)
    if not route:
        return False
    if not (
        _gw_condition(route, 'Accepted', 'shop-gateway', gateway.CTRL)
        and _gw_condition(route, 'ResolvedRefs', 'shop-gateway', gateway.CTRL)
    ):
        return False
    if not any(
        p.get('name') == 'shop-gateway'
        and p.get('namespace', 'shop-mig') == 'shop-mig'
        and p.get('sectionName') in (None, 'https')
        for p in route.get('spec', {}).get('parentRefs', [])
    ):
        return False
    if 'shop.example.com' not in route.get('spec', {}).get('hostnames', []):
        return False
    rules = route.get('spec', {}).get('rules', [])
    for req_path in ('/', '/api'):
        if not any(
            any(
                (m.get('path') or {}).get('type', 'PathPrefix') == 'PathPrefix'
                and (m.get('path') or {}).get('value') == req_path
                for m in rule.get('matches', [])
            )
            and any(
                b.get('name') == 'web'
                and b.get('port') == 80
                and b.get('namespace', 'shop-mig') == 'shop-mig'
                and b.get('kind', 'Service') == 'Service'
                for b in rule.get('backendRefs', [])
            )
            for rule in rules
        ):
            return False
    svc_name = _gw_frontend('shop-mig', 'shop-gateway')
    return (
        _g9_probe(svc_name, 'shop.example.com', '/') == 'web'
        and _g9_probe(svc_name, 'shop.example.com', '/api') == 'web'
    )


def _n33_web_pod():
    for p in get('pods', 'frontend')['items']:
        if (
            p.get('metadata', {}).get('labels', {}).get('app') == 'web'
            and not p['metadata'].get('deletionTimestamp')
        ):
            return p['metadata']['name']
    return None


def setup(q, s):
    if q == 'G9':
        return g9_setup(s)

    if q == 'N31':
        ns_init(s, 'dns-lab')
        create(pod(
            'backend', 'dns-lab',
            [{'name': 'nginx', 'image': 'nginx:1.27', 'ports': [{'containerPort': 80}]}],
            labels={'app': 'backend'},
        ))
        create(service('backend-svc', 'dns-lab', port=80, target=80, sel={'app': 'backend'}))
        until(
            lambda: ready('backend', 'dns-lab') and bool(get('pod/backend', 'dns-lab').get('status', {}).get('podIP')),
            'backend Pod',
        )
        p = get('pod/backend', 'dns-lab')
        svc = get('svc/backend-svc', 'dns-lab')
        s['pod_uid'] = uid(p)
        s['svc_uid'] = uid(svc)
        s['svc_ip'] = svc['spec']['clusterIP']
        s['pod_ip'] = p['status']['podIP']
        s['pod_dns'] = s['pod_ip'].replace('.', '-') + '.dns-lab.pod.cluster.local'
        s['svc_dns'] = 'backend-svc.dns-lab.svc.cluster.local'
        create(pod('dns-probe', 'dns-lab', [container()]))
        try:
            until(lambda: ready('dns-probe', 'dns-lab'), 'DNS probe Pod')
            until(
                lambda: (
                    s['svc_ip'] in k('-n', 'dns-lab', 'exec', 'dns-probe', '--', 'nslookup', s['svc_dns']).split()
                    and s['pod_ip'] in k('-n', 'dns-lab', 'exec', 'dns-probe', '--', 'nslookup', s['pod_dns']).split()
                ),
                'DNS resolution for backend Service and Pod',
                180,
            )
        finally:
            subprocess.run(
                ['kubectl', '--request-timeout=20s', '-n', 'dns-lab', 'delete', 'pod', 'dns-probe',
                 '--ignore-not-found', '--wait=true', '--timeout=30s'],
                capture_output=True, text=True, timeout=40,
            )
        return

    if q == 'N32':
        ns_init(s, 'edge-web')
        c = server(name='echo', port=8080)
        c['ports'] = []
        d = create(deploy('echo', [c], 'edge-web', 2))
        until(lambda: rolled('echo', 'edge-web', 2), 'echo deployment')
        s['uid'] = uid(d)
        return

    if q == 'N33':
        ns_init(s, 'frontend', 'backend', 'external')
        create(deploy('api', [server('ok', 8080)], 'backend'))
        create(service('api', 'backend', 80, 8080, {'app': 'api'}))
        create(deploy('web', [container()], 'frontend'))
        create(pod('other', 'frontend', [container()], {'app': 'other'}))
        create(pod('rogue', 'external', [container()], {'app': 'web'}))
        until(
            lambda: (
                rolled('api', 'backend', 1)
                and rolled('web', 'frontend', 1)
                and ready('other', 'frontend')
                and ready('rogue', 'external')
                and bool(_n33_web_pod())
                and request('frontend', _n33_web_pod(), 'http://api.backend/') == 'ok'
            ),
            'N33 workloads and baseline HTTP connectivity',
            180,
        )
        folder = HOME / 'netpol-options'
        folder.mkdir(mode=0o700, parents=True, exist_ok=True)
        files = {
            'policy-a.yaml': '''apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-api
  namespace: backend
spec:
  podSelector:
    matchLabels:
      app: api
  policyTypes:
    - Ingress
  ingress:
    - from:
        - namespaceSelector:
            matchLabels:
              kubernetes.io/metadata.name: frontend
        - namespaceSelector: {}
          podSelector:
            matchLabels:
              app: web
      ports:
        - protocol: TCP
          port: 8080
''',
            'policy-b.yaml': '''apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-api
  namespace: backend
spec:
  podSelector:
    matchLabels:
      app: api
  policyTypes:
    - Ingress
  ingress:
    - from:
        - namespaceSelector:
            matchLabels:
              kubernetes.io/metadata.name: frontend
          podSelector:
            matchLabels:
              app: web
      ports:
        - protocol: TCP
          port: 8080
''',
            'policy-c.yaml': '''apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-api
  namespace: backend
spec:
  podSelector:
    matchLabels:
      app: api
  policyTypes:
    - Ingress
  ingress:
    - ports:
        - protocol: TCP
          port: 8080
''',
        }
        hashes = {}
        for fname, body in files.items():
            fpath = folder / fname
            save(fpath, body)
            hashes[fname] = hashlib.sha256(fpath.read_bytes()).hexdigest()
        s['hashes'] = hashes
        return

    if q == 'N34':
        ns_init(s, 'tls-lab')
        hosts_file = Path('/etc/hosts')
        orig_hosts = hosts_file.read_text()
        filtered = [
            line for line in orig_hosts.splitlines()
            if not any(tok == 'secure.lab' for tok in line.split('#', 1)[0].split())
        ]
        new_hosts = ('\n'.join(filtered) + '\n') if filtered else ''
        if new_hosts != orig_hosts:
            hosts_file.write_text(new_hosts)
        s['had_hosts_entry'] = new_hosts != orig_hosts
        with tempfile.TemporaryDirectory() as tmp:
            key = Path(tmp) / 'tls.key'
            crt = Path(tmp) / 'tls.crt'
            call(
                'openssl', 'req', '-new', '-x509', '-newkey', 'rsa:2048', '-nodes',
                '-days', '2', '-subj', '/CN=secure.lab',
                '-addext', 'subjectAltName=DNS:secure.lab',
                '-keyout', str(key), '-out', str(crt),
            )
            k('-n', 'tls-lab', 'create', 'secret', 'tls', 'secure-site-tls',
              '--key', str(key), '--cert', str(crt))
        nginx_conf = '''events {}
http {
    server {
        listen 443 ssl;
        server_name secure.lab;
        ssl_certificate /etc/nginx/tls/tls.crt;
        ssl_certificate_key /etc/nginx/tls/tls.key;
        ssl_protocols TLSv1.2 TLSv1.3;
        location / {
            return 200 "ok\\n";
        }
    }
}
'''
        create(resource('ConfigMap', 'secure-site-nginx', 'tls-lab', data={'nginx.conf': nginx_conf}))
        c = {
            'name': 'nginx',
            'image': 'nginx:1.27',
            'ports': [{'containerPort': 443}],
            'readinessProbe': {'tcpSocket': {'port': 443}, 'periodSeconds': 2},
            'volumeMounts': [
                {'name': 'cfg', 'mountPath': '/etc/nginx/nginx.conf', 'subPath': 'nginx.conf'},
                {'name': 'tls', 'mountPath': '/etc/nginx/tls', 'readOnly': True},
            ],
        }
        vols = [
            {'name': 'cfg', 'configMap': {'name': 'secure-site-nginx'}},
            {'name': 'tls', 'secret': {'secretName': 'secure-site-tls'}},
        ]
        d = create(deploy('secure-site', [c], 'tls-lab', 1, volumes=vols))
        svc = create(service('secure-site', 'tls-lab', 443, 443, {'app': 'secure-site'}))
        s['deploy_uid'] = uid(d)
        s['svc_uid'] = uid(svc)
        s['svc_ip'] = svc['spec']['clusterIP']
        until(lambda: rolled('secure-site', 'tls-lab', 1), 'secure-site rollout')
        return

    if q == 'S18':
        s['cluster'] = get('ns/kube-system')['metadata']['uid']
        s['context'] = k('config', 'current-context')
        require(not get('sc/local-wait', optional=True), 'StorageClass local-wait already exists')
        scs = get('sc')['items']
        if not any(_is_default_sc(sc) for sc in scs):
            require(not get('sc/legacy-standard', optional=True), 'StorageClass legacy-standard already exists')
            decoy = resource(
                'StorageClass', 'legacy-standard', api='storage.k8s.io/v1',
                provisioner='kubernetes.io/no-provisioner',
                volumeBindingMode='Immediate',
            )
            decoy['metadata']['annotations'] = {V1_DEFAULT_SC: 'true'}
            create(decoy)
        return

    raise ValueError(f'Unknown lab {q}')


def check(q, s):
    if q == 'G9':
        return g9_check(s)

    if q == 'N31':
        p = get('pod/backend', 'dns-lab', optional=True)
        svc = get('svc/backend-svc', 'dns-lab', optional=True)
        if not p or not svc:
            return False
        if uid(p) != s['pod_uid'] or uid(svc) != s['svc_uid']:
            return False
        if p.get('status', {}).get('podIP') != s['pod_ip'] or svc['spec'].get('clusterIP') != s['svc_ip']:
            return False
        if not ready('backend', 'dns-lab'):
            return False
        svc_txt = answer('service-dns.txt')
        pod_txt = answer('pod-dns.txt')
        return (
            s['svc_dns'] in svc_txt
            and s['svc_ip'] in svc_txt.split()
            and s['pod_dns'] in pod_txt
            and s['pod_ip'] in pod_txt.split()
        )

    if q == 'N32':
        d = get('deploy/echo', 'edge-web', optional=True)
        if not d or uid(d) != s['uid'] or not rolled('echo', 'edge-web', 2):
            return False
        cs = d['spec']['template']['spec']['containers']
        if len(cs) != 1:
            return False
        ports = cs[0].get('ports') or []
        if not any(
            pt.get('name') == 'http' and pt.get('containerPort') == 8080 and pt.get('protocol', 'TCP') == 'TCP'
            for pt in ports
        ):
            return False
        svc = get('svc/echo-svc', 'edge-web', optional=True)
        if not svc:
            return False
        sp = svc['spec']
        if sp.get('type') != 'NodePort' or sp.get('selector') != {'app': 'echo'}:
            return False
        svc_ports = sp.get('ports') or []
        if len(svc_ports) != 1:
            return False
        p0 = svc_ports[0]
        if not (
            p0.get('port') == 80
            and p0.get('targetPort') == 'http'
            and p0.get('nodePort') == 30088
            and p0.get('protocol', 'TCP') == 'TCP'
        ):
            return False
        ing = get('ingress/echo-ingress', 'edge-web', optional=True)
        if not ing:
            return False
        ing_ok = any(
            r.get('host') == 'echo.lab'
            and any(
                pt.get('path') == '/echo'
                and pt.get('pathType') == 'Prefix'
                and pt.get('backend', {}).get('service', {}).get('name') == 'echo-svc'
                and pt.get('backend', {}).get('service', {}).get('port', {}).get('number') == 80
                for pt in (r.get('http') or {}).get('paths') or []
            )
            for r in (ing.get('spec', {}).get('rules') or [])
        )
        if not ing_ok:
            return False
        ips = [
            a['address']
            for node in get('nodes')['items']
            for a in node.get('status', {}).get('addresses', [])
            if a.get('type') == 'InternalIP'
        ]
        if not ips:
            return False
        for attempt in range(4):
            if attempt:
                time.sleep(2)
            for ip in ips:
                host_ip = f'[{ip}]' if ':' in ip else ip
                try:
                    if call('curl', '--noproxy', '*', '--max-time', '4', '-fsS', f'http://{host_ip}:30088/', seconds=8) == 'echo':
                        return True
                except (RuntimeError, subprocess.TimeoutExpired):
                    pass
        return False

    if q == 'N33':
        folder = HOME / 'netpol-options'
        for fname, digest in s['hashes'].items():
            fpath = folder / fname
            if not fpath.is_file() or fpath.is_symlink():
                return False
            if hashlib.sha256(fpath.read_bytes()).hexdigest() != digest:
                return False
        nps = get('netpol', 'backend')['items']
        if len(nps) != 1:
            return False
        expected_spec = {
            'podSelector': {'matchLabels': {'app': 'api'}},
            'policyTypes': ['Ingress'],
            'ingress': [{
                'from': [{
                    'namespaceSelector': {'matchLabels': {'kubernetes.io/metadata.name': 'frontend'}},
                    'podSelector': {'matchLabels': {'app': 'web'}},
                }],
                'ports': [{'protocol': 'TCP', 'port': 8080}],
            }],
        }
        if nps[0].get('spec') != expected_spec:
            return False
        if not (
            rolled('api', 'backend', 1)
            and rolled('web', 'frontend', 1)
            and ready('other', 'frontend')
            and ready('rogue', 'external')
        ):
            return False
        web_pod = _n33_web_pod()
        if not web_pod:
            return False
        for attempt in range(3):
            if attempt:
                time.sleep(2)
            if (
                request('frontend', web_pod, 'http://api.backend/') == 'ok'
                and denied('frontend', 'other', 'http://api.backend/')
                and denied('external', 'rogue', 'http://api.backend/')
            ):
                return True
        return False

    if q == 'N34':
        cm = get('cm/secure-site-nginx', 'tls-lab', optional=True)
        if not cm:
            return False
        conf = (cm.get('data') or {}).get('nginx.conf', '')
        stripped = '\n'.join(line.split('#', 1)[0] for line in conf.splitlines())
        directives = re.findall(r'\bssl_protocols\s+([^;]+);', stripped)
        if not directives or not all(d.split() == ['TLSv1.3'] for d in directives):
            return False
        if not rolled('secure-site', 'tls-lab', 1):
            return False
        svc = get('svc/secure-site', 'tls-lab', optional=True)
        if not svc or svc['spec'].get('clusterIP') != s['svc_ip']:
            return False
        host_ips = [
            parts[0]
            for line in Path('/etc/hosts').read_text().splitlines()
            for parts in [line.split('#', 1)[0].split()]
            if len(parts) >= 2 and 'secure.lab' in parts[1:]
        ]
        if not host_ips or set(host_ips) != {s['svc_ip']}:
            return False
        tls13_ok = False
        for attempt in range(3):
            if attempt:
                time.sleep(2)
            p13 = subprocess.run(
                ['curl', '--noproxy', '*', '-sk', '--max-time', '5', '--tlsv1.3', 'https://secure.lab/'],
                capture_output=True, text=True, timeout=10,
            )
            if p13.returncode == 0 and p13.stdout.strip() == 'ok':
                tls13_ok = True
                break
        if not tls13_ok:
            return False
        p12 = subprocess.run(
            ['curl', '--noproxy', '*', '-sk', '--max-time', '5', '--tls-max', '1.2', 'https://secure.lab/'],
            capture_output=True, text=True, timeout=10,
        )
        return p12.returncode != 0

    if q == 'S18':
        if k('config', 'current-context') != s['context'] or get('ns/kube-system')['metadata']['uid'] != s['cluster']:
            return False
        sc = get('sc/local-wait', optional=True)
        if not sc:
            return False
        if sc.get('provisioner') != 'rancher.io/local-path':
            return False
        if sc.get('volumeBindingMode') != 'WaitForFirstConsumer':
            return False
        defaults = [x['metadata']['name'] for x in get('sc')['items'] if _is_default_sc(x)]
        return defaults == ['local-wait']

    return False

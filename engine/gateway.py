"""Envoy Gateway fixtures for disposable, empty Kubernetes playgrounds."""
from workloads import *
import socket,hashlib
EG='envoy-gateway-system'
API='gateway.networking.k8s.io/v1'
CTRL='gateway.envoyproxy.io/gatewayclass-controller'
STALL=('L43b','L44b','L45b','L46b')
CROSS=('L41a','L16a','L41b','L33b','m11')
def frontend(n):
    items=get('svc',EG)['items']
    return next(o['metadata']['name'] for o in items if o['metadata'].get('labels',{}).get('gateway.envoyproxy.io/owning-gateway-namespace')==n and o['metadata']['labels'].get('gateway.envoyproxy.io/owning-gateway-name')=='edge')
def condition(o,t,parent=False):
    status=o.get('status',{})
    cs=status.get('conditions',[]) if not parent else [c for p in status.get('parents',[]) if p['controllerName']==CTRL and p['parentRef']['name']=='edge' for c in p.get('conditions',[])]
    return any(c['type']==t and c['status']=='True' and c.get('observedGeneration')==o['metadata']['generation'] for c in cs)
def plan(q):
    n='shop' if q.startswith('m') else 'edge' if q in ('L16a','L16b') else 'cka-gw'
    rn='apps' if q in ('L41a','L41b') else 'shop' if q in ('L16a','L16b','L33b') else n
    bn='data' if q in ('m11','L33b') else rn if q in ('L41a','L16a','L16b') else n
    route='orders' if q in ('L16a','L16b','L33b') else 'store' if q.startswith('m') else 'shop'
    host='store.lab' if q in ('m10','m11','L16b','L15b') else 'app.example.com'
    return n,rn,bn,route,host
def install():
    ensure_helm()
    require(not get('ns/'+EG,optional=True) and not get('crd/envoyproxies.gateway.envoyproxy.io',optional=True),'Existing Envoy installation. Use a fresh playground.')
    require(len(get('nodes')['items'])<=2 and get('node/controlplane',optional=True),'Use a fresh Killercoda kubeadm machine.')
    folder=HOME/'cka-mock'
    call('helm','pull','oci://docker.io/envoyproxy/gateway-helm','--version','v1.10.1','--destination',str(folder),seconds=160)
    chart=folder/'gateway-helm-v1.10.1.tgz'
    require(hashlib.sha256(chart.read_bytes()).hexdigest()=='dfbd40989c21e3a75434e45c5bbf0ecd4cdf5a05443861eaa4f1d80782cc3148','Unexpected chart digest')
    call('helm','install','eg',str(chart),'-n',EG,'--create-namespace','--wait','--timeout','5m',seconds=365)
    until(lambda:rolled('envoy-gateway',EG),'Envoy controller')
def cert(n,name,host,create_secret=True):
    prefix='tls' if name=='edge-tls' else name
    key=str(HOME/(prefix+'.key'));crt=str(HOME/(prefix+'.crt'))
    call('openssl','req','-new','-x509','-newkey','rsa:2048','-nodes','-days','2','-subj','/CN='+host,'-addext','subjectAltName=DNS:'+host,'-keyout',key,'-out',crt)
    if create_secret:k('-n',n,'create','secret','tls',name,'--key',key,'--cert',crt)
def setup(q,s):
    if q=='G9':
        import scenarios_net_storage
        return scenarios_net_storage.g9_setup(s)
    n,rn,bn,r,h=plan(q)
    names=list(dict.fromkeys([n,rn,bn]+(['apps'] if q=='L46a' else [])))
    ns_init(s,*names)
    install()
    cls='public' if q.startswith('m') else 'cka-eg'
    save(HOME/'gateway.txt',f'Gateway {n}/edge   Class {cls}\nRoute {rn}/{r}   Host {h}\nBackend namespace {bn}   HTTP 80   HTTPS 443\nProxy namespace {EG}. Match owning-gateway-name AND owning-gateway-namespace.\n')
    if q=='L45a':create(resource('GatewayClass','unused',api=API,spec=dict(controllerName='example.com/wrong')))
    if q in ('L34b','L45a'):return
    if q in ('L44b','L43b'):k('-n',EG,'scale','deploy/envoy-gateway','--replicas=0');until(lambda:not get('deploy/envoy-gateway',EG)['status'].get('replicas'),'controller stopped')
    create(resource('GatewayClass',cls,api=API,spec=dict(controllerName=CTRL)))
    if q not in STALL:until(lambda:condition(get('gatewayclass/'+cls),'Accepted'),'accepted class')
    if q in ('L34a','L44a','L35a'):return
    app='orders' if q in ('L33b','m11') else 'api' if q in ('L37b','m10') else 'web'
    for name in [app]+(['api'] if q=='L36a' else ['canary'] if q in ('L36b','L37a') else []):
        backend=server(name,80)
        if q=='L38a':backend['command'][2]=backend['command'][2].replace('exec httpd','cp /www/index.html /www/app && exec httpd')
        create(pod(name,bn,[backend]))
        o=service(name,bn,8081 if q=='L37b' else 80,80,{'app':'wrong'} if q=='L42b' else None)
        s['service']=create(o)['metadata']['uid']
        until(lambda:ready(name,bn),'backend '+name)
    if q=='m10':return
    listener=dict(name='http',protocol='HTTP',port=80,hostname=h)
    if rn!=n and q not in ('L41a','L16a'):listener['allowedRoutes']={'namespaces':{'from':'All'}}
    ls=[listener]
    if q in ('L39b','L40a','L16b','L15b'):
        cert(n,'edge-tls',h,q!='L39b')
        sec=dict(listener,name='secure',protocol='HTTPS',port=443,tls={'mode':'Terminate','certificateRefs':[{'name':'edge-tls'}]})
        if q=='L15b':
            cert(n,'shop-tls',h);cert(n,'primary','app.example.com')
            sec['tls']['certificateRefs'][0]['name']='primary'
            ls=[dict(sec,name='primary',hostname='app.example.com'),sec]
        if q=='L40a':ls.append(sec)
        if q=='L16b':ls=[sec]
    gateway=resource('Gateway','edge',n,API,spec=dict(gatewayClassName=cls,listeners=ls))
    create(gateway)
    if q=='L46a':
        other=copy.deepcopy(gateway);other['metadata']['namespace']='apps';create(other)
    if q=='L38a':
        create(resource('Ingress','old',n,'networking.k8s.io/v1',spec=dict(rules=[dict(host=h,http=dict(paths=[dict(path='/app',pathType='Prefix',backend=dict(service=dict(name='web',port={'number':80})))]))])))
    if q in ('L35b','L38a','L46a'):return
    parent=dict(name='edge',sectionName='web' if q in ('L39a','L33a') else 'secure' if q in ('L40a','L15b','L16b') else 'http')
    if rn!=n:parent['namespace']=n
    ref=dict(name='web-typo' if q=='L42a' else app,port=8080 if q in ('L37b','L47a') else 80)
    if bn!=rn:ref['namespace']=bn
    route=resource('HTTPRoute',r,rn,API,spec=dict(parentRefs=[parent],hostnames=['wrong.lab' if q=='L16b' else h],rules=[dict(backendRefs=[ref])]))
    create(route)
    if q in ('L45b','L46b'):
        until(lambda:condition(get('httproute/'+r,rn),'Accepted',True),'accepted baseline route')
        k('-n',EG,'scale','deploy/envoy-gateway','--replicas=0')
        until(lambda:not get('deploy/envoy-gateway',EG)['status'].get('replicas'),'controller stopped')
        if q=='L45b':patch('httproute/'+r,rn,{'spec':{'hostnames':[h,'other.example.com']}})
        else:
            route['metadata']['name']='new';route['spec']['hostnames']=['new.example.com'];create(route)
def probe(n,h,path='/',header=None,tls=False,redirect=False):
    with socket.socket() as sock:
        sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
    proc=subprocess.Popen(['kubectl','-n',EG,'port-forward','svc/'+frontend(n),str(port)+(':443' if tls else ':80')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    try:
        for _ in range(25):
            if proc.poll()!=None:raise RuntimeError('Proxy unavailable')
            try:
                with socket.create_connection(('127.0.0.1',port),.3):break
            except OSError:time.sleep(.15)
        return call('curl','--noproxy','*','--max-time','5','-fsS','--resolve',f'{h}:{port}:127.0.0.1','-H','Host: '+h, *(['-H',header] if header else []), *(['--cacert',str(HOME/'tls.crt')] if tls and not (HOME/'shop-tls.crt').exists() else ['--cacert',str(HOME/'shop-tls.crt')] if tls else []), *(['-o','/dev/null','-w','%{http_code} %{redirect_url}'] if redirect else []),('https' if tls else 'http')+f'://{h}:{port}'+path)
    finally:proc.terminate();proc.wait(timeout=3)
def check(q,s):
    if q=='G9':
        import scenarios_net_storage
        return scenarios_net_storage.g9_check(s)
    n,rn,bn,r,h=plan(q)
    def answer(f):return (HOME/f).read_text().strip()
    cls='public' if q.startswith('m') else 'cka-eg'
    o=get('gatewayclass/'+cls)
    if not condition(o,'Accepted') or o['spec']['controllerName']!=CTRL:return False
    if q=='L34a':return answer('controller')==CTRL and all(x+'.gateway.networking.k8s.io' in answer('resources') for x in ('gateways','gatewayclasses','httproutes'))
    if q=='L44a':return answer('controller').split()==[EG,'envoy-gateway']
    if q=='L45a':return get('gatewayclass/unused')['spec']['controllerName']=='example.com/wrong'
    if q=='L34b':return True
    gw=get('gateway/edge',n)
    listeners=gw['spec']['listeners']
    if q=='L35a':
        l=listeners[0]
        return len(listeners)==1 and l['name']=='http' and l['hostname']==h and l['protocol']=='HTTP' and l['port']==80 and condition(gw,'Programmed')
    if q=='L46a':return answer('frontend')==frontend(n)
    route=get('httproute/'+r,rn)
    if not all(condition(route,t,True) for t in ('Accepted','ResolvedRefs')):return False
    if q in STALL and not rolled('envoy-gateway',EG):return False
    if q=='L46b' and not condition(get('httproute/new',rn),'Accepted',True):return False
    if q in ('L38b','L43a','L47b') and answer('response')!='web':return False
    if q in ('L41a','L16a'):
        ns=listeners[0]['allowedRoutes']['namespaces']
        if ns['from']!='Selector' or ns['selector']['matchLabels']!={'gateway-access':'allowed'}:return False
    if q in ('L41b','L33b','m11'):
        grants=get('referencegrants',bn)['items']
        if len(grants)!=1:return False
        g=grants[0]['spec']
        if g['from']!=[dict(group='gateway.networking.k8s.io',kind='HTTPRoute',namespace=rn)] or g['to']!=[dict(group='',kind='Service',name='web' if q=='L41b' else 'orders')]:return False
    if q=='L36a':return probe(n,h,'/health')=='api' and probe(n,h)=='web' and any(m.get('path')=={'type':'Exact','value':'/health'} for rule in route['spec']['rules'] for m in rule.get('matches',[]))
    if q=='L36b':return probe(n,h,header='X-Version: beta')=='canary' and probe(n,h)=='web'
    if q=='L37a':
        weights={a['name']:a.get('weight',1) for a in route['spec']['rules'][0]['backendRefs']}
        return weights['web']==4*weights['canary']>0 and probe(n,h) in ('web','canary')
    if q in ('L16b','L15b','L39b','L40a'):
        if probe(n,h,tls=True)!='web':return False
        if q=='L39b':return probe(n,h)=='web'
        if q=='L40a':return probe(n,h,'/health',redirect=True).replace(':443/','/')=='301 https://'+h+'/health'
        return True
    if q=='L38a' and not get('ingress/old',n,True):return False
    if q=='L42b' and get('svc/web',n)['metadata']['uid']!=s['service']:return False
    if q=='L40b':return probe(n,h,'/app')=='web'
    if q in ('L38a','m10'):
        path='/app' if q=='L38a' else '/api'
        return any(m.get('path',{}).get('value')==path for rule in route['spec']['rules'] for m in rule.get('matches',[])) and probe(n,h,path)==('api' if q=='m10' else 'web')
    return probe(n,h)==('orders' if q in ('L33b','m11') else 'api' if q=='L37b' else 'web')


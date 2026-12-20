"""Small polling reconciler for shop/atlas. Uses only the Python standard library."""
import json
import os
from pathlib import Path
import ssl
import time
from urllib.error import HTTPError
from urllib.request import Request, urlopen

SA = Path('/var/run/secrets/kubernetes.io/serviceaccount')
NS = os.environ['WATCH_NAMESPACE']
IMAGE = os.environ['CHILD_IMAGE']
API = 'https://kubernetes.default.svc'
BOOK = f'/apis/lab.example/v1/namespaces/{NS}/books/atlas'
DEPLOY = f'/apis/apps/v1/namespaces/{NS}/deployments'


def request(path, method='GET', obj=None):
    headers = {'Authorization': 'Bearer ' + (SA / 'token').read_text().strip(),
               'Content-Type': 'application/merge-patch+json' if method == 'PATCH' else 'application/json'}
    data = json.dumps(obj).encode() if obj is not None else None
    req = Request(API + path, headers=headers, method=method, data=data)
    try:
        with urlopen(req, context=ssl.create_default_context(cafile=str(SA / 'ca.crt')), timeout=6) as response:
            return json.load(response)
    except HTTPError as err:
        if method == 'GET' and err.code == 404:
            return None
        raise


def reconcile():
    book = request(BOOK)
    if not book or book['metadata'].get('deletionTimestamp'):
        return
    meta = book['metadata']
    replicas = book['spec']['replicas']
    owner = dict(apiVersion='lab.example/v1', kind='Book', name='atlas', uid=meta['uid'], controller=True)
    path = DEPLOY + '/atlas'
    child = request(path)
    if not child:
        labels = {'app': 'atlas'}
        reader = dict(name='reader', image=IMAGE, imagePullPolicy='IfNotPresent',
                      command=['python', '-m', 'http.server', '8080', '--directory', '/tmp'],
                      readinessProbe=dict(tcpSocket=dict(port=8080), periodSeconds=2),
                      securityContext=dict(allowPrivilegeEscalation=False, readOnlyRootFilesystem=True,
                                           capabilities={'drop': ['ALL']}))
        pod = dict(automountServiceAccountToken=False, containers=[reader],
                   securityContext=dict(runAsNonRoot=True, runAsUser=10001, seccompProfile={'type': 'RuntimeDefault'}))
        child = request(DEPLOY, 'POST', dict(apiVersion='apps/v1', kind='Deployment',
                        metadata=dict(name='atlas', namespace=NS, ownerReferences=[owner]),
                        spec=dict(replicas=replicas, selector=dict(matchLabels=labels),
                                  template=dict(metadata=dict(labels=labels), spec=pod))))
        print('Created Deployment atlas for Book', meta['uid'])
    if not any(all(r.get(k) == v for k, v in owner.items()) for r in child['metadata'].get('ownerReferences', [])):
        print('Refusing to change an unrelated Deployment named atlas')
        return
    if child['spec']['replicas'] != replicas:
        child = request(path, 'PATCH', dict(metadata=dict(resourceVersion=child['metadata']['resourceVersion']),
                                            spec=dict(replicas=replicas)))
    status = child.get('status', {})
    ready = (status.get('observedGeneration') == child['metadata']['generation'] and
             all(status.get(k) == replicas for k in ('replicas', 'updatedReplicas', 'availableReplicas', 'readyReplicas')))
    condition = dict(type='Ready', status='True' if ready else 'False',
                     reason='DeploymentAvailable' if ready else 'Progressing', observedGeneration=meta['generation'])
    desired = dict(conditions=[condition], observedGeneration=meta['generation'])
    if book.get('status') != desired:
        request(BOOK + '/status', 'PATCH', dict(metadata=dict(resourceVersion=meta['resourceVersion']), status=desired))
        print('Book atlas', condition['reason'])


if __name__ == '__main__':
    while True:
        try:
            reconcile()
        except (OSError, ValueError, KeyError) as exc:
            print('Reconciliation failed, retrying:', exc)
        time.sleep(3)

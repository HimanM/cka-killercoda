"""P6 standalone operator lab. The written review set does not call this module."""
import json
from pathlib import Path
import shutil

from exam import call, ensure_helm, get, k
from workloads import create, ns_init, require, resource, rolled

SOURCE = Path(__file__).resolve().parent / 'fixtures' / 'books'
DEST = Path('/opt/books')
CRD = 'crd/books.lab.example'
FILES = ('crds.yaml', 'sample.yaml', 'controller/Chart.yaml', 'controller/values.yaml',
         'controller/templates/operator.yaml', 'controller/reconcile.py')


def stage(folder):
    require(not folder.exists() and not folder.is_symlink(), f'{folder} already exists. Start a fresh session.')
    shutil.copytree(SOURCE, folder, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
    for name in FILES:
        require((folder / name).is_file() and (folder / name).stat().st_size, f'Missing lab file {name}')
    chart = str(folder / 'controller')
    call('helm', 'lint', chart)
    rendered = call('helm', 'template', 'librarian', chart, '-n', 'tools')
    require('kind: Deployment' in rendered and 'def reconcile()' in rendered, 'Incomplete operator chart')
    image = next(line.split(': ', 1)[1].strip('"') for line in rendered.splitlines()
                 if line.strip().startswith('image: '))
    return image


def warm_image(image):
    # Use the same image as both workloads. Never start the operator for the learner.
    name = 'p6-image-check'
    probe = resource('Pod', name, 'shop', spec=dict(
        restartPolicy='Never', automountServiceAccountToken=False,
        containers=[dict(name='check', image=image, imagePullPolicy='IfNotPresent',
                         command=['python', '-c', 'import ssl, urllib.request'])]))
    create(probe)
    try:
        call('kubectl', '-n', 'shop', 'wait', '--for=jsonpath={.status.phase}=Succeeded',
             'pod/' + name, '--timeout=150s', seconds=165)
    finally:
        k('-n', 'shop', 'delete', 'pod/' + name, '--wait=false', '--ignore-not-found')


def setup(state):
    ensure_helm()
    require(not get(CRD, optional=True), 'Existing Book CRD. Start a fresh session.')
    image = stage(DEST)
    ns_init(state, 'shop', 'tools')
    warm_image(image)
    state['book_image'] = image


def check(state):
    crd = get(CRD, optional=True)
    spec = crd.get('spec', {})
    require(spec.get('scope') == 'Namespaced' and spec.get('names', {}).get('kind') == 'Book'
            and any(v['name'] == 'v1' and v['served'] for v in spec.get('versions', []))
            and any(c['type'] == 'Established' and c['status'] == 'True'
                    for c in crd.get('status', {}).get('conditions', [])), 'Establish books.lab.example first.')
    releases = json.loads(call('helm', 'list', '-n', 'tools', '-o', 'json'))
    require(any(r['name'] == 'librarian' and r['status'] == 'deployed' and r['chart'] == 'librarian-1.0.0'
                for r in releases), 'Install the supplied librarian chart in tools.')
    operator = get('deploy/librarian', 'tools')
    require(operator['metadata']['annotations'].get('meta.helm.sh/release-name') == 'librarian'
            and operator['spec']['template']['spec']['serviceAccountName'] == 'librarian'
            and rolled('librarian', 'tools'), 'Wait for tools/librarian to finish rolling out.')
    book = get('books.lab.example/atlas', 'shop')
    status = book.get('status', {})
    generation = book['metadata']['generation']
    require(book['spec']['replicas'] == 1 and status.get('observedGeneration') == generation
            and any(c['type'] == 'Ready' and c['status'] == 'True' and c.get('observedGeneration') == generation
                    for c in status.get('conditions', [])), 'Wait for the current sample Book to report Ready.')
    child = get('deploy/atlas', 'shop')
    require(any(r.get('controller') and r['apiVersion'] == 'lab.example/v1' and r['kind'] == 'Book'
                and r['name'] == 'atlas' and r['uid'] == book['metadata']['uid']
                for r in child['metadata'].get('ownerReferences', [])), 'Check the child owner UID.')
    require(child['spec']['template']['spec']['containers'][0]['image'] == state['book_image']
            and rolled('atlas', 'shop') and child.get('status', {}).get('readyReplicas') == 1,
            'Wait for the operator-created shop/atlas Deployment to become available.')
    return True

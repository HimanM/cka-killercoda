"""Check the published edition with stdlib. Use --index only after rebuilding the book."""
import hashlib
import json
from pathlib import Path
import re
import sys

BASE = Path(__file__).resolve().parent
REPO = BASE.parent
INDEX = BASE / 'answers/guide.json'
SITES = ('https://kubernetes.io/docs/', 'https://kubernetes.io/blog/',
         'https://helm.sh/docs/', 'https://gateway-api.sigs.k8s.io/')


def read(name):
    return json.loads((BASE / name).read_text(encoding='utf8'))


def digest():
    h = hashlib.sha256()
    for name in ('questions.json', 'sets.json', 'recovery.json', 'practice.py',
                 'answers/help.json', 'answers/examples.json', 'answers/navigation.json'):
        h.update(name.encode() + b'\0' + (BASE / name).read_bytes())
    return h.hexdigest()


def examples():
    result = {}
    for item in read('answers/examples.json'):
        for q in item['ids']:
            assert q not in result, q
            result[q] = [dict(title=item['title'], yaml=item['yaml'])]
    return result


def index(pdf):
    # Only the release editor needs PyMuPDF. CI checks the content and PDF fingerprints.
    import fitz
    assert pdf.parent == REPO / 'docs'
    version = int(re.fullmatch(r'CKA-Field-Guide-v(\d+).pdf', pdf.name)[1])
    samples = examples()
    with fitz.open(pdf) as doc:
        pages = {t.split()[0]: n for level, t, n in doc.get_toc() if level == 2}
        data = dict(edition=version, pdf='docs/' + pdf.name, pages=len(doc),
                    pdf_sha256=hashlib.sha256(pdf.read_bytes()).hexdigest(),
                    source_sha256=digest(), questions={})
        for q, row in read('questions.json').items():
            page = pages[row['lesson']]
            assert re.search(r'startexam (?:cka-mock )?' + q + r'\b',
                             ' '.join(doc[page-1].get_text().split())), (q, page)
            data['questions'][q] = dict(page=page, samples=samples.get(q, []))
    INDEX.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf8')


def check():
    meta = read('answers/guide.json')
    notes = read('answers/navigation.json')
    helpdata = read('answers/help.json')
    questions = read('questions.json')
    assert set(questions) == set(meta['questions']) == set(notes)
    pdf = REPO / meta['pdf']
    assert pdf.name == f"CKA-Field-Guide-v{meta['edition']}.pdf"
    assert hashlib.sha256(pdf.read_bytes()).hexdigest() == meta['pdf_sha256'], 'PDF index is stale'
    assert meta['source_sha256'] == digest(), 'Refresh the guide and its index after editing the course'
    assert meta['pdf'] in (REPO / 'README.md').read_text()
    samples = examples()
    assert set(samples) <= set(questions)
    for q, item in meta['questions'].items():
        assert item.get('page') is None or (0 < item['page'] <= meta['pages']), (q, item)
        assert item['samples'] == samples.get(q, []), q
        assert item['samples'] or '```yaml' in helpdata[q]['solution'], q
        n = notes[q]
        for r in [n, *n.get('references', [])]:
            assert r['url'].startswith(SITES) and r['title'], (q, r)
        assert n['find'] and n['query'] and helpdata[q]['tip'] and helpdata[q]['solution']
    print(f"Edition {meta['edition']} / {meta['pages']} pages / {len(notes)} guides / {len(samples)} extra YAML examples")


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '--index':
        index(Path(sys.argv[2]).resolve())
    check()

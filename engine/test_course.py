"""Offline consistency and written-check tests. Never contact a Kubernetes cluster."""
import json,re,subprocess,tempfile
from pathlib import Path
import labs,practice,exam
from collections import Counter
ENGINE=Path(__file__).resolve().parent
ROOT=ENGINE.parent
def read(p):return json.loads(p.read_text())
def walk(p):
    if (p/'index.json').is_file():
        yield p
    else:
        for o in read(p/'structure.json')['items']:
            yield from walk(p/o['path'])
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        labs.HOME=Path(tmp)
        for q,c in labs.BANK.items():
            if c['mode']!='decision':continue
            f=labs.HOME/(q+'.answer')
            f.write_text('unanswered')
            assert not labs.check(q,{}),q
            f.write_text(c['answers'][0])
            assert labs.check(q,{}),q
    answers=read(ENGINE/'answers/help.json')
    raw=read(ENGINE/'questions.json')
    for q,row in raw.items():
        if row['mode']!='practical':continue
        objects=row.get('setup',[])+row.get('want',[])
        for ns,client in re.findall(r'-n (\S+) exec (\S+)',answers[q]['solution']):
            if '/' not in client:
                assert any(o['kind']=='Pod' and o['metadata']['name']==client and
                           o['metadata']['namespace']==ns for o in objects),(q,ns,client)
        for obj in row.get('want',[]):
            spec=obj.get('spec',{})
            spec=spec.get('template',{}).get('spec',spec)
            text=row['prompt']+' '+row.get('note','')
            for ct in spec.get('containers',[])+spec.get('initContainers',[]):
                assert ct['image'] in text and ct['name'] in text,(q,ct['name'])
                for mount in ct.get('volumeMounts',[]):
                    assert mount['name'] in text and mount['mountPath'] in text,(q,mount)
    for q in ('N5','N28','J13'):
        clients={(o['metadata']['namespace'],o['metadata']['name']):o['spec']['containers'][0]['image'] for o in labs.BANK[q]['setup'] if o['kind']=='Pod'}
        commands=re.findall(r'-n (\S+) exec (\S+) -- (\S+)',answers[q]['solution'])
        assert commands,q
        for ns,name,tool in commands:
            assert (ns,name) in clients,(q,ns,name)
            if clients[ns,name].startswith('busybox:'):assert tool in ('wget','nslookup'),q
        if q=='N5':assert {(ns,name) for ns,name,tool in commands}=={('tools','good'),('tools','wrong'),('shop','local')}
    practice.enrich(labs.BANK)
    import recovery
    assert set(practice.NATIVE)==set(recovery.IDS)|{'T11','T25'}
    for q in set(practice.NATIVE)|{'T'+str(i) for i in range(1,34)}:
        assert labs.BANK[q]['mode']=='cluster',q
    matrix=(ROOT/'ENVIRONMENTS.md').read_text()
    for q,task in practice.NATIVE.items():
        assert any(f'[{q}](' in row and task in row for row in matrix.splitlines()),q
    folders=list(walk(ROOT))
    assert len(folders)==len(set(folders))==525, len(folders)
    assert set(folders)=={i.parent for i in ROOT.rglob('index.json')}
    assert all((ROOT/i['path']/'structure.json').exists() for i in read(ROOT/'structure.json')['items'])
    native=set(re.findall(r'\[Open\]\(https://killercoda.com/himan-cka/course/([^)]*)\)',(ROOT/'CATALOG.md').read_text()+(ROOT/'SETS.md').read_text()))
    assert native=={str(path.relative_to(ROOT)) for path in folders}
    setup_sh=(ENGINE/'fault/setup.sh').read_text()
    count2=set(re.search(r'case "\$1" in ([^\)]+)\) count=2;;',next(l for l in setup_sh.splitlines() if 'count=2' in l)).group(1).split('|'))
    singles=[];steps=0
    for p in folders:
        o=read(p/'index.json')
        assert o['backend']['imageid'] in {'kubernetes-kubeadm-2nodes','ubuntu-4GB','kubernetes-kubeadm-1node-4GB'},p
        if len(o['details']['steps'])>1:assert o['backend']['imageid']=='kubernetes-kubeadm-2nodes',p
        for f in o['details']['intro'].values():assert (p/f).exists()
        preview=(p/'intro.md').read_text().split('\n---\n',1)[0].strip()
        for step,item in enumerate(o['details']['steps']):
            q=item['title'].split()[0];task=(p/item['text']).read_text()
            panel=task.split('Select **Check**',1)[0].strip()
            if not step:
                label='**'+item['title']+'**\n\n' if len(o['details']['steps'])>1 else ''
                assert preview==label+panel,(p,q)
            assert not panel.startswith('## ') and item['title']!=o['title'],q
            row=raw[q] if p.parent.name=='reviews' else labs.BANK[q]
            assert not panel.startswith('#### '), (p, q)
            assert row['prompt'] in panel and row.get('note','') in panel,q
            if row['mode']=='decision':
                assert row['challenge'] in panel and q+'.answer' in panel,q
            elif row['mode']=='mock':
                idx=int(q[1:])
                assert exam.NS[exam.group(idx)] in panel and row['prompt'] in exam.question(idx),q
            assert '<details>' not in panel
            if len(o['details']['steps'])==1:
                singles.append(q)
                expected={'cluster':'kubernetes-kubeadm-2nodes','kind':'ubuntu-4GB','gateway':'kubernetes-kubeadm-1node-4GB','decision':'kubernetes-kubeadm-2nodes'}.get(labs.BANK[q]['mode'],'kubernetes-kubeadm-2nodes')
                assert o['backend']['imageid']==expected,q
                assert labs.BANK[q]['prompt'] in task,q
                if labs.BANK[q]['mode']!='decision':
                    assert '`' in panel, f'{q}: missing click-to-copy backticks'
                    assert not re.search(r'`(?:vi|cd|verifyexam|source|docker exec|cat|ssh)\s+[^`]+`', panel), (q, 'copyable command in prompt', panel)
                    assert not re.search(r'(?:Native two-node lab\.|Adapted lab\.|paper symptom|paper ports|Worker w2|exam-worker represents|See K\d+)', panel, re.I), (q, 'meta leak', panel)
                    assert not re.search(r'^(?:Repair|Network|Gateway)\s+\d+\s*/|^[AB]\s{2,}', row['prompt']), (q, 'prefix leak', row['prompt'])
                if labs.BANK[q]['mode']=='kind' and q not in count2:
                    assert 'exam-worker' not in panel, (q, '1-node kind mentions exam-worker')
                if q in practice.NATIVE:
                    assert '.answer' not in task,q
            else:
                assert json.loads((ENGINE/'questions.json').read_text())[q]['prompt'] in task,q
            assert task.count('</details>')==task.count('<details>')==2 and 'startexam help '+q in task,q
            assert (p/item['verify']).read_text().strip().endswith('verifyexam '+q)
            import navigation
            answer=task.split('<summary>Solution and commands</summary>')[1]
            assert navigation.guidance(q) in answer,q
            assert len(navigation.NOTES[q]['why'])>100,q
            if q in ('J33','J34','J11','L32a','L5b','B3'):
                prompt=task.split('<details>')[0]
                assert all(x not in prompt.lower() for x in ['old.local','loop','selector','coredns','corefile','legacy']),q
            if q=='T36':
                assert all(x not in panel.lower() for x in ['front-proxy','6444']),q
            if q=='T40':
                assert all(x not in panel.lower() for x in ['settings.conf','app.conf']),q
            if q=='T42':
                assert all(x not in panel.lower() for x in ['config.yml','drop-in','10-kubeadm.conf']),q
            if q=='T43':
                assert all(x not in panel.lower() for x in ['schedular','controller-manager.cfg']),q
            steps+=1
    assert sorted(singles)==sorted(labs.BANK) and steps==803, (len(singles), steps)
    for folder in (ENGINE, ROOT/'web'):
        for f in folder.rglob('*'):
            if f.is_file() and f.resolve()!=Path(__file__).resolve() and f.suffix in ('.py','.json','.md','.sh','.js','.css'):
                txt=f.read_text(encoding='utf-8',errors='ignore').lower()
                for term in ('kubeacademy','devopswithkosa','ka_lib'):
                    assert term not in txt, (str(f), term)
    for body in {f.read_text() for f in ROOT.rglob('*.sh')}:subprocess.run(['bash','-n'],input=body,text=True,check=True)
    print(len(folders),'scenarios,',steps,'steps,',len(singles),'individual IDs')
    print(Counter(c['mode'] for c in labs.BANK.values()))


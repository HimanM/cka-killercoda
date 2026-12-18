"""Build all Killercoda Markdown steps and their individual Check handlers."""
import json,re
from pathlib import Path
from collections import defaultdict
r=Path(__file__).resolve().parent
bank=json.loads((r/'questions.json').read_text())
def write(p,s):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(s.rstrip()+'\n')
    if p.suffix=='.sh':p.chmod(0o755)
def dump(p,obj):write(p,json.dumps(obj,indent=2,ensure_ascii=False))
def order(key):
    m=re.fullmatch(r'([a-zA-Z])(\d+)([ab]?)',key)
    return m[1],int(m[2]),m[3]
decisions=sorted([q for q in bank if bank[q]['mode']=='decision'],key=order)
sets={str(5+n//6):decisions[n:n+6] for n in range(0,len(decisions),6)}
sets.update({'53':['D6','X16b','D12','N28'],'54':['W3','X15a','J6','J13'],
             '55':['N2','W19','S6','P16'],'56':['W7','N27','X11a','D12'],
             '57':['B7','B8','W13','D12'],'58':['D10','X16b','J13','N28'],
             '59':['X22b','X19a','X15a','J6'],'60':['N5','W19','J13','N28']})
for n in range(53,61):
    spaces=[ns for q in sets[str(n)] for ns in bank[q]['spaces']]
    assert len(spaces)==len(set(spaces)),(n,spaces)
dump(r/'sets.json',sets)
groups=defaultdict(list)
courses={'q':'Single mock questions','m':'Timed paper','B':'Break and repair','D':'Scheduling','W':'Workloads','N':'Services and networking','J':'Network troubleshooting','A':'Administration and access','P':'Helm and Kustomize','G':'Gateway API','T':'Recovery','S':'Storage','F':'Exam techniques','U':'Quick access','X':'Curriculum pairs','L':'Incident drills','K':'Killercoda practice','sets':'Live mock sets','reviews':'Written review sets'}
brief=['Placement','Application repair','Service traffic','Release handoff']
table=['# Find a question by PDF ID','','Install once in a fresh playground. Use one ID per attempt. The ID links to the question text. For the native left panel, open the matching scenario in the synced creator area.','','| ID | Topic | Check | Start | Verify |','| --- | --- | --- | --- | --- |']
keys=['# Short answer key','','Use the exact values shown, separated by spaces. These are checkpoints. Consult the named PDF lesson for the complete solution.','']
idx=['# Mock sets','','Each set uses one playground. Work in order. In a native launch each step has its own Check button. In the terminal run `startexam 1` for the first set and `verifyexam 1` to check the set.','','| Set | Check | IDs |','| --- | --- | --- |']
def slug(q):
    if q.startswith('q'):return 'q%02d'%int(q[1:])
    return q.lower()
def generate(selection,qs,folder,title,group):
    d=r/folder
    mode=bank[qs[0]]['mode']
    groups[group].append({'path':'../'+folder} if '/' not in folder else {'path':folder.split('/')[-1]})
    steps=[]
    for i,q in enumerate(qs):
        c=bank[q];suffix=str(i+1) if i else ''
        task='task'+suffix+'.md';verify='verify'+suffix+'.sh'
        intro='## '+q+' · '+c['title']+'\n\n'+c['prompt']+'\n\n'
        if c.get('note'):intro+=c['note']+'\n\n'
        if mode=='decision':
            intro+='**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.\n\n'+c['challenge']+'\n\nWrite only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.\n\n`vi ~/'+q+'.answer`\n\n'
        elif mode=='fault':
            intro+='Use only this nested cluster. In every terminal run `source ~/fault/env` and confirm `kubectl config current-context` returns `kind-exam` before working.\n\n'
        elif q in ['q16','q17','q18','q19','q20']:intro+='`cd ~/cka-mock/release`\n\n'
        intro+='Select **Check** after solving. For details run `verifyexam '+q+'`. Read the prompt again with `cat ~/'+q+'.txt`. Verify runtime behavior separately.\n'
        write(d/task,intro)
        write(d/verify,'#!/bin/bash\nexport PATH="$HOME/.local/bin:$PATH"\ntest -f "$HOME/.cka-start/ready" || exit 1\nexec verifyexam '+q)
        steps.append({'title':q+' · '+c['title'],'text':task,'verify':verify})
    backend='ubuntu-4GB' if mode=='fault' else 'ubuntu' if mode=='decision' else 'kubernetes-kubeadm-2nodes'
    dump(d/'index.json',dict(title=title,description=mode.capitalize()+' exercise · '+', '.join(qs),backend=dict(imageid=backend),details=dict(intro=dict(text='intro.md',background='background.sh',foreground='foreground.sh'),steps=steps)))
    write(d/'intro.md','## '+title+'\n\nSetup starts automatically. Wait for **Ready** in the terminal, then open the first step. Do not reinstall or rerun setup. '+('The lab creates a disposable kind cluster. Allow several minutes for image pulls. ' if mode=='fault' else '')+'If setup stops, inspect `~/.cka-start/setup.log`.')
    write(d/'background.sh','''#!/bin/bash
set -eu
umask 077
export PATH="$HOME/.local/bin:$PATH"
mkdir "$HOME/.cka-start"
exec >"$HOME/.cka-start/setup.log" 2>&1
trap 'touch "$HOME/.cka-start/failed"' EXIT
git clone --depth 1 --branch main https://github.com/HimanM/cka-killercoda.git "$HOME/cka-killercoda"
cd "$HOME/cka-killercoda"
python3 exam.py install
'''+('''for n in $(seq 1 60); do
    if kubectl --request-timeout=3s get --raw=/readyz 2>/dev/null | grep -qx ok; then break; fi
    sleep 2
done
''' if mode in ['mock','practical'] else '')+'startexam '+selection+''' --yes
touch "$HOME/.cka-start/ready"
trap - EXIT
''')
    write(d/'foreground.sh','''#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
echo 'Preparing this attempt...'
for n in $(seq 1 480); do
    if test -f "$HOME/.cka-start/ready" || test -f "$HOME/.cka-start/failed"; then break; fi
    sleep 2
done
if test -f "$HOME/.cka-start/ready"; then
    echo 'Ready. Open the first step to see the question and Check button.'
    cat "$HOME/'''+qs[0]+'''.txt"
else
    tail -15 "$HOME/.cka-start/setup.log"
fi
''')
for n in range(1,61):
    qs=['q'+str(j) for j in range(n*5-4,n*5+1)] if n<=4 else sets[str(n)]
    group='sets' if n<=4 or n>=53 else 'reviews'
    title='Set '+str(n)+' · '+(brief[n-1] if n<=4 else ('Live '+', '.join(qs)) if n>=53 else 'Review '+qs[0]+' to '+qs[-1])
    path='set-'+str(n) if group=='sets' else 'reviews/set-'+str(n)
    generate(str(n),qs,path,title,group)
    idx.append(f'| [{n}]({path}) | '+('Live mock' if group=='sets' else 'Written')+' | '+', '.join(qs)+' |')
for q in sorted(bank,key=order):
    group=q[0];c=bank[q]
    path=slug(q) if group=='q' else 'course-'+group.lower()+'/'+slug(q)
    generate(q,[q],path,q+' · '+c['title'],group)
    table.append(f'| [{q}]({path}/task.md) | '+c['title']+' | '+c['mode']+' | `startexam '+q+'` | `verifyexam '+q+'` |')
    if c['mode']=='decision':keys.extend(['## '+q+' · '+c['title'],c['challenge'],'`'+c['answers'][0]+'`',''])
root=[]
for g,title in courses.items():
    group='course-'+g.lower() if len(g)==1 else g
    if g in ('q','sets'):
        for item in groups[g]:root.append({'path':item['path'][3:]})
    else:
        dump(r/group/'structure.json',dict(title=title,description=str(len(groups[g]))+' scenarios',items=groups[g]))
        root.append({'path':group})
dump(r/'structure.json',dict(items=root))
for name,lines in [('CATALOG.md',table),('SETS.md',idx),('answers/decisions.md',keys)]:write(r/name,'\n'.join(lines))
print('Scenarios:',sum(map(len,groups.values())))


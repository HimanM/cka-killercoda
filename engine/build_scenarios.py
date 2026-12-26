"""Build all Killercoda Markdown steps and their individual Check handlers."""
import json,re,practice,advanced,navigation,exam
from pathlib import Path
from collections import defaultdict
engine=Path(__file__).resolve().parent
r=engine.parent
bank=json.loads((engine/'questions.json').read_text())
helpdata=json.loads((engine/'answers/help.json').read_text())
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
dump(engine/'sets.json',sets)
groups=defaultdict(list)
courses={'q':'Single mock questions','m':'Timed paper','B':'Break and repair','D':'Scheduling','W':'Workloads','N':'Services and networking','J':'Network troubleshooting','A':'Administration and access','P':'Helm and Kustomize','G':'Gateway API','T':'Recovery, events and logs','S':'Storage','F':'Exam techniques','U':'Quick access','X':'Curriculum pairs','L':'Incident drills','K':'Killercoda practice','sets':'Live mock sets','reviews':'Written review sets'}
brief=['Placement','Application repair','Service traffic','Release handoff']
def launch(path):return 'https://killercoda.com/himan-cka/course/'+path
table=['# Find a question by PDF ID','','Choose **Open** for the native lab with automatic setup. To read the question here, select its ID. The last two columns apply to a terminal installation.','','| ID | Course | Topic | Check | Start | Verify |','| --- | --- | --- | --- | --- | --- |']
keys=['# Short answer key','','Use the exact values shown, separated by spaces. These are checkpoints. Consult the named PDF lesson for the complete solution.','']
idx=['# Mock sets','','Choose Open to start a set in its own playground. The number links to the source files. Work in order. In a native launch each step has its own Check button. In the terminal run `startexam 1` for the first set and `verifyexam 1` to check the set.','','| Set | Course | Check | IDs |','| --- | --- | --- | --- |']
def slug(q):
    if q.startswith('q'):return 'q%02d'%int(q[1:])
    return q.lower()
def generate(selection,qs,folder,title,group):
    d=r/folder
    mode=bank[qs[0]]['mode']
    groups[group].append({'path':folder.split('/')[-1]})
    steps=[]
    for i,q in enumerate(qs):
        c=bank[q];suffix=str(i+1) if i else ''
        task='task'+suffix+'.md';verify='verify'+suffix+'.sh'
        # The player prints the scenario and step titles above the Markdown.
        intro=''
        if mode=='decision':
            intro+='**Written checkpoint.** No cluster resources are provisioned.\n\n'
        if mode=='mock':
            intro+='**Namespace:** `'+exam.NS[exam.group(int(q[1:]))]+'`\n\n'
        intro+=c['prompt']+'\n\n'
        if c.get('note'):intro+=c['note']+'\n\n'
        if mode=='decision':
            intro+='### Question\n\n'+c['challenge']+'\n\nWrite only the requested values in order, separated by spaces with exact capitalization, and save them to `~/'+q+'.answer`.\n\n'
        elif mode=='fault':
            intro+='Use cluster context `kind-exam` (environment file `~/fault/env`).\n\n'
        elif q in ['q16','q17','q18','q19','q20']:intro+='Work in directory `~/cka-mock/release`.\n\n'
        if not i:
            label=('**'+q+' · '+c['title']+'**\n\n') if len(qs)>1 else ''
            first_question=label+intro.rstrip()
        intro+='Select **Check** when finished.\n'
        a=helpdata.get('review/'+q,helpdata[q]) if group=='reviews' else helpdata[q]
        intro+='\n<details><summary>Tip</summary>\n\n'+a['tip']+'\n\n</details>\n'
        intro+='\n<details><summary>Solution and commands</summary>\n\n'
        # Copy only. Never execute a repair by opening the answer.
        intro+=navigation.guidance(q)
        solution=re.sub(r'(?m)^```$', '```{{copy}}',a['solution'])
        intro+=solution.strip()+(navigation.inspection(q) if group!="reviews" else "")+'\n\n</details>\n\nTerminal help: startexam help '+q+'\n'
        write(d/task,intro)
        write(d/verify,'#!/bin/bash\nexport PATH="$HOME/.local/bin:/usr/local/bin:$PATH"\ntest -f "$HOME/.cka-start/ready" || exit 1\nexec verifyexam '+q)
        step_title=q+' · '+(c['title'] if len(qs)>1 else ('Written checkpoint' if mode=='decision' else 'Hands-on'))
        steps.append({'title':step_title,'text':task,'verify':verify})
    backend='ubuntu-4GB' if mode=='kind' else 'kubernetes-kubeadm-1node-4GB' if mode=='gateway' else 'kubernetes-kubeadm-2nodes'
    dump(d/'index.json',dict(title=title,description=('Written checkpoint · ' if mode=='decision' else 'Two-node cluster lab · ' if selection in practice.NATIVE else mode.capitalize()+' exercise · ')+', '.join(qs),backend=dict(imageid=backend),details=dict(intro=dict(text='intro.md',background='background.sh',foreground='foreground.sh'),steps=steps)))
    warning=('**Disposable two-node cluster.** Setup interrupts a control-plane dependency. The API outage is intentional. Stay in this terminal. Ready means the incident has been confirmed.\n\n' if selection in ['T25','T11'] else '**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.\n\n' if selection in practice.NATIVE else '**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.\n\n' if mode=='decision' else '')
    if selection=='B1':
        warning='**Disposable two-node lab.** Setup removes Cilium from this session. Ready means both nodes have reported a missing network plugin. The API remains available.\n\n'
    setup='Wait for **Ready** before working. Open the first step for **Check** and hints.'
    if mode=='kind':setup+=' Allow several minutes for the nested cluster.'
    setup+=' If setup fails, inspect `~/.cka-start/setup.log`.'
    write(d/'intro.md',first_question+'\n\n---\n\n'+warning+setup)
    write(d/'background.sh','''#!/bin/bash
set -eu
umask 077
export PATH="$HOME/.local/bin:/usr/local/bin:$PATH"
mkdir -p "$HOME/.cka-start"
rm -f "$HOME/.cka-start/ready" "$HOME/.cka-start/failed"
exec >"$HOME/.cka-start/setup.log" 2>&1
trap 'touch "$HOME/.cka-start/failed"' EXIT
for tool in python3 git curl openssl; do
    if ! command -v "$tool" >/dev/null; then
        apt-get update -qq
        DEBIAN_FRONTEND=noninteractive apt-get install -y python3 git curl openssl
        break
    fi
done
rm -rf "$HOME/cka-killercoda"
git clone --depth 1 --branch main https://github.com/HimanM/cka-killercoda.git "$HOME/cka-killercoda"
cd "$HOME/cka-killercoda"
python3 exam.py install
'''+('''ready=0
for n in $(seq 1 90); do
    if kubectl --request-timeout=3s get --raw=/readyz 2>/dev/null | grep -qx ok; then ready=1; break; fi
    sleep 2
done
test "$ready" -eq 1
''' if mode in ('mock','practical','cluster','gateway') else '')+'startexam '+selection+''' --yes
# Print the first task only. Leave launcher, hint and grading commands in the text file.
test -s "$HOME/'''+qs[0]+'''.txt"
sed -e '/^Fresh playground after install:/,$d' -e '/^Fresh playground after installation:/d' -e '/^Full set instead:/d' -e '/^Read: cat /d' -e '/^Verify: verifyexam /d' "$HOME/'''+qs[0]+'''.txt" > "$HOME/.cka-start/question"
test -s "$HOME/.cka-start/question"
touch "$HOME/.cka-start/ready"
trap - EXIT
''')
    # Killercoda types every foreground line in the learner's shell. Clear its
    # echo immediately, then clear the waiting message when the task is ready.
    env = '. ~/fault/env && ' if mode=='kind' else 'alias k=kubectl && '
    write(d/'foreground.sh', 'clear; echo "Preparing the lab…"; '
          'for i in {1..600}; do [[ -f ~/.cka-start/ready || -f ~/.cka-start/failed ]] && break; sleep 2; done; '
          'unset i; clear; if [[ -f ~/.cka-start/ready ]]; then '+env+
          'echo "Ready" && cat ~/.cka-start/question; '
          'else echo "Setup did not finish. See ~/.cka-start/setup.log"; fi')
for n in range(1,61):
    qs=['q'+str(j) for j in range(n*5-4,n*5+1)] if n<=4 else sets[str(n)]
    group='sets' if n<=4 or n>=53 else 'reviews'
    title='Set '+str(n)+' · '+(brief[n-1] if n<=4 else ('Live '+', '.join(qs)) if n>=53 else 'Review '+qs[0]+' to '+qs[-1])
    path=group+'/set-'+str(n)
    generate(str(n),qs,path,title,group)
    idx.append(f'| [{n}]({path}) | [Open]({launch(path)}) | '+('Live mock' if group=='sets' else 'Written')+' | '+', '.join(qs)+' |')
practice.enrich(bank)
courses.pop('L')
courses.update({'incidents':'L1–L23 · Workload and cluster incidents','network-labs':'L24–L33 · Network incidents','gateway-labs':'L34–L47 · Gateway incidents'})
matrix=['# Standalone environment matrix','','Use a fresh session for each ID. In written sets the original decision version is used instead. See README for prerequisites.','','| ID | Environment | Practical task and scope |','| --- | --- | --- |']
for q in sorted(bank,key=order):
    group=q[0];c=bank[q]
    if group=='L':
        number=order(q)[1]
        group='incidents' if number<=23 else 'network-labs' if number<=33 else 'gateway-labs'
    path=('course-'+group.lower() if len(group)==1 else group)+'/'+slug(q)
    generate(q,[q],path,q+' · '+c['title'],group)
    if q in advanced.IDS:
        image='Isolated kind' if c['mode']=='kind' else 'Two-node kubeadm'
        matrix.append(f"| [{q}]({path}/task.md) | {image} | {c['prompt'].splitlines()[0]} |")
    elif q in practice.CASES:
        scope=c['prompt'].splitlines()[0] if q=='B1' else (practice.NATIVE.get(q) or c['note'].split(' Use context `kind-exam`')[0].split(' Envoy Gateway is installed.')[0]).splitlines()[0]
        image={'cluster':'Two-node kubeadm','kind':'Isolated kind','gateway':'Envoy Gateway'}[c['mode']]
        matrix.append(f"| [{q}]({path}/task.md) | {image} | {scope} |")
    elif c['mode']=='gateway':
        matrix.append(f"| [{q}]({path}/task.md) | Envoy Gateway | {c['prompt'].splitlines()[0]} |")
    table.append(f'| [{q}]({path}/task.md) | [Open]({launch(path)}) | '+c['title']+' | '+c['mode']+' | `startexam '+q+'` | `verifyexam '+q+'` |')
    if c['mode']=='decision':keys.extend(['## '+q+' · '+c['title'],c['challenge'],'`'+c['answers'][0]+'`',''])
write(r/'ENVIRONMENTS.md','\n'.join(matrix))
root=[]
for g in ['sets','q','m','B','incidents','network-labs','gateway-labs','T','J','N','G','A','D','W','S','P','X','F','U','K','reviews']:
    title=courses[g]
    group='course-'+g.lower() if len(g)==1 else g
    dump(r/group/'structure.json',dict(title=title,description=str(len(groups[g]))+' scenarios',items=groups[g]))
    root.append({'path':group})
dump(r/'structure.json',dict(items=root))
for name,lines in [('CATALOG.md',table),('SETS.md',idx),('engine/answers/decisions.md',keys)]:write(r/name,'\n'.join(lines))
print('Scenarios:',sum(map(len,groups.values())))


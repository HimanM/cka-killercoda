"""Rebuild the self-contained Killercoda scenarios after changing exam.py."""
from pathlib import Path
import json,subprocess
import exam
base=Path(__file__).resolve().parent
topics=['Node selector','Required Pod affinity','Preferred anti-affinity','Toleration','Topology spread',
        'Service repair','ConfigMap reference','RBAC','Web ingress','Container resources',
        'Service selector','Target port','Echo ingress','Application egress','DNS egress',
        'Helm install','Helm upgrade','Kustomize base','Render an overlay','Draft an HPA']
setup="""#!/bin/bash
set -eu
umask 077
export PATH="$HOME/.local/bin:$PATH"
mkdir "$HOME/.cka-start"
exec >"$HOME/.cka-start/setup.log" 2>&1
trap 'touch "$HOME/.cka-start/failed"' EXIT
cat >"$HOME/.cka-start/exam.py" <<'CKA_END'
@SOURCE@
CKA_END
python3 "$HOME/.cka-start/exam.py" install
for n in {1..60}; do
    if kubectl --request-timeout=3s get --raw=/readyz 2>/dev/null | grep -qx ok; then break; fi
    sleep 2
done
startexam cka-mock @CHOICE@ --yes
touch "$HOME/.cka-start/ready"
trap - EXIT
"""
foreground="""#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
echo 'Preparing the playground. Wait for the question text.'
for n in {1..180}; do
    if test -f "$HOME/.cka-start/ready" || test -f "$HOME/.cka-start/failed"; then break; fi
    sleep 2
done
if test -f "$HOME/.cka-start/ready"; then
    cat "$HOME/cka-questions.txt"
else
    echo 'Setup failed or timed out. Check the creator debug view and ~/.cka-start/setup.log'
    tail -20 "$HOME/.cka-start/setup.log"
fi
"""
items=[]
for choice in ['1','2','3','4']+['q'+str(j) for j in range(1,21)]:
    qs=exam.numbers(choice)
    g=exam.group(qs[0])
    single=len(qs)==1
    title=('Q%02d · '%qs[0]+topics[qs[0]-1] if single else 'Set '+choice+' · '+exam.TOPICS[g])
    slug='q%02d'%qs[0] if single else 'set-'+choice
    d=base/slug
    d.mkdir(exist_ok=True)
    items.append({'path':slug})
    intro='Use this disposable control plane. Wait until the question appears. The environment prepares itself. Do not run the installer again. Allow time for Pods to start.'
    if g==3:
        intro+=' If Helm is missing the initializer downloads the official Linux amd64 Helm 4.0.5 archive and checks its SHA-256 before installation.'
    text='Work in **'+exam.NS[g]+'**. Read `cat ~/cka-questions.txt` in the terminal.\n\n'
    if g==3:
        text+='First run `cd ~/cka-mock/release`.\n\n'
    for j in qs:
        text+=f'## Q{j} · {topics[j-1]}\n\n{exam.PROMPTS[j-1]}\n\nCheck with `verifyexam cka-mock q{j}`.\n\n'
    text+=f'Use **Check** or `verifyexam cka-mock {choice}` to grade this attempt. Test actual behavior separately. A matching policy can pass even if the network does not enforce it.\n'
    index={'title':title,'description':'CKA practice with automatic setup and object checks',
           'details':{'intro':{'text':'intro.md','background':'background.sh','foreground':'foreground.sh'},
           'steps':[{'title':title,'text':'task.md','verify':'verify.sh'}]},
           'backend':{'imageid':'kubernetes-kubeadm-2nodes'}}
    files={'index.json':json.dumps(index,indent=2,ensure_ascii=False)+'\n','intro.md':intro+'\n','task.md':text,
           'background.sh':setup.replace('@SOURCE@',(base/'exam.py').read_text().rstrip()).replace('@CHOICE@',choice),
           'foreground.sh':foreground,'verify.sh':'#!/bin/bash\nexport PATH="$HOME/.local/bin:$PATH"\nverifyexam cka-mock '+choice+'\n'}
    for name,content in files.items():
        f=d/name
        f.write_text(content)
        if name.endswith('.sh'):
            f.chmod(0o755)
            subprocess.run(['bash','-n',str(f)],check=True)
(base/'structure.json').write_text(json.dumps({'items':items},indent=2)+'\n')


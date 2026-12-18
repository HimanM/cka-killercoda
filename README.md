# CKA practice on Killercoda

Start a single question, a five-question mock or all 20 graded tasks. Each start prepares the Kubernetes objects and writes the questions to the control-plane home directory. A separate 16-case timed paper includes worked solutions and a manual scoring guide. All tasks are original practice exercises.

## Start in a fresh playground

1. Open the [Killercoda CKA playground](https://killercoda.com/playgrounds/scenario/cka). Wait for the terminal. Stay on the control plane, using the same account throughout.
2. Check that the context belongs to this disposable lab. Run these commands once per session.

```bash
kubectl config current-context
kubectl get nodes
git clone --depth 1 https://github.com/HimanM/cka-killercoda.git
cd cka-killercoda
python3 exam.py install
```

3. Choose **one** start command. For example, to attempt the placement set, run the following and type `START` when prompted.

```bash
startexam cka-mock 1
```

4. Wait for initial Pods to become Ready. Read the task, make the changes yourself, then check your work.

```bash
cat ~/cka-questions.txt
cat ~/q1.txt
kubectl -n place get pods -o wide
verifyexam cka-mock q1
verifyexam cka-mock 1
```

For **just q1**, use `startexam cka-mock q1` in step 3. The spelling `starexam` works too. Keep the clone in place during the attempt. You can run the commands from any directory after installation. To switch sets or retry from scratch, open a fresh playground. Reopening an initialized question shows the prompt and preserves your changes.

## Choose a set

| Start | Content | Namespace | Suggested time |
| --- | --- | --- | --- |
| `startexam cka-mock 1` | q1–q5 · placement | place | 30 min |
| `startexam cka-mock 2` | q6–q10 · application repair | repair | 30 min |
| `startexam cka-mock 3` | q11–q15 · Service traffic | pathlab | 25 min |
| `startexam cka-mock 4` | q16–q20 · Helm, Kustomize and HPA | release-lab | 25 min |
| `startexam cka-mock all` | all four sets | all four | 110 min + review |

Work through each set in order. Free Killercoda sessions last up to an hour. Split the sets across sessions if needed. For q16–q20, run `cd ~/cka-mock/release` after starting. The chart, values and prerequisite revisions for your chosen task are created automatically. In q15 the earlier egress rule is present already. Do not recreate the clients or install a CNI.

## Start or verify one question

Use the start column only after step 2 in a fresh session. Within a set, go straight to the read column. The checker evaluates only initialized questions.

| Task | Start alone | Read | Grade |
| --- | --- | --- | --- |
| [Q1 · Node selector](q01/task.md) | `startexam cka-mock q1` | `cat ~/q1.txt` | `verifyexam cka-mock q1` |
| [Q2 · Required Pod affinity](q02/task.md) | `startexam cka-mock q2` | `cat ~/q2.txt` | `verifyexam cka-mock q2` |
| [Q3 · Preferred anti-affinity](q03/task.md) | `startexam cka-mock q3` | `cat ~/q3.txt` | `verifyexam cka-mock q3` |
| [Q4 · Toleration](q04/task.md) | `startexam cka-mock q4` | `cat ~/q4.txt` | `verifyexam cka-mock q4` |
| [Q5 · Topology spread](q05/task.md) | `startexam cka-mock q5` | `cat ~/q5.txt` | `verifyexam cka-mock q5` |
| [Q6 · Service repair](q06/task.md) | `startexam cka-mock q6` | `cat ~/q6.txt` | `verifyexam cka-mock q6` |
| [Q7 · ConfigMap reference](q07/task.md) | `startexam cka-mock q7` | `cat ~/q7.txt` | `verifyexam cka-mock q7` |
| [Q8 · RBAC](q08/task.md) | `startexam cka-mock q8` | `cat ~/q8.txt` | `verifyexam cka-mock q8` |
| [Q9 · Web ingress](q09/task.md) | `startexam cka-mock q9` | `cat ~/q9.txt` | `verifyexam cka-mock q9` |
| [Q10 · Container resources](q10/task.md) | `startexam cka-mock q10` | `cat ~/q10.txt` | `verifyexam cka-mock q10` |
| [Q11 · Service selector](q11/task.md) | `startexam cka-mock q11` | `cat ~/q11.txt` | `verifyexam cka-mock q11` |
| [Q12 · Target port](q12/task.md) | `startexam cka-mock q12` | `cat ~/q12.txt` | `verifyexam cka-mock q12` |
| [Q13 · Echo ingress](q13/task.md) | `startexam cka-mock q13` | `cat ~/q13.txt` | `verifyexam cka-mock q13` |
| [Q14 · Application egress](q14/task.md) | `startexam cka-mock q14` | `cat ~/q14.txt` | `verifyexam cka-mock q14` |
| [Q15 · DNS egress](q15/task.md) | `startexam cka-mock q15` | `cat ~/q15.txt` | `verifyexam cka-mock q15` |
| [Q16 · Helm install](q16/task.md) | `startexam cka-mock q16` | `cat ~/q16.txt` | `verifyexam cka-mock q16` |
| [Q17 · Helm upgrade](q17/task.md) | `startexam cka-mock q17` | `cat ~/q17.txt` | `verifyexam cka-mock q17` |
| [Q18 · Kustomize base](q18/task.md) | `startexam cka-mock q18` | `cat ~/q18.txt` | `verifyexam cka-mock q18` |
| [Q19 · Render an overlay](q19/task.md) | `startexam cka-mock q19` | `cat ~/q19.txt` | `verifyexam cka-mock q19` |
| [Q20 · Draft an HPA](q20/task.md) | `startexam cka-mock q20` | `cat ~/q20.txt` | `verifyexam cka-mock q20` |

## Read the score

`verifyexam cka-mock` checks the whole current attempt. Use `verifyexam cka-mock 3` for the traffic set or `verifyexam cka-mock all` for a combined attempt. A successful check prints PASS. CHECK means an expected condition was missing or unreadable. Look at the error, inspect the object, repair it and run the same checker again. The verifier returns zero only when all selected checks pass.

The grader checks requested object fields, identities, Helm history and rendered files. It uses a server dry run for q20. It does not deploy your proposed HPA. It cannot prove that Pods ran, that a controller reconciled, or that traffic took the intended path. Check these separately. In the appropriate set, run the same client tests before and after changes.

```bash
kubectl -n repair exec good -- wget -T 3 -O- http://front/
kubectl -n repair exec bad -- wget -T 3 -O- http://front/
kubectl -n pathlab exec probe -- nslookup entry.pathlab
kubectl -n pathlab exec probe -- wget -T 3 -O- http://entry/
kubectl -n pathlab exec outsider -- wget -T 3 -O- http://entry/
```

After the policies are in place, good and probe should receive the page. Bad and outsider should fail on HTTP. A failed baseline invalidates a negative test. Flannel alone does not enforce NetworkPolicy. Check for an enforcing component before scoring traffic. DNS rules assume standard kube-dns labels.

**Worked answers** · [Placement](answers/mock-a/README.md) · [Repairs](answers/mock-b/README.md) · [Traffic](answers/mock-c/README.md) · [Releases](answers/mock-d/README.md). The examples use `k` for kubectl. Type `alias k=kubectl` in your interactive shell if needed.

## Timed paper

These are independent tasks with a [manual rubric](answers/timed/M3.md) and [worked solutions](answers/timed). After step 2 choose one row. Timing excludes setup. The launcher writes the case into your home directory and any supporting files into `~/cka-mock/NN`. It creates the required namespaces and starting objects on supported clusters. For m5, use `cd ~/cka-mock/05`.

| Case | Start | Read | Mode |
| --- | --- | --- | --- |
| [M01 · API refusal](timed/01/question.txt) | `startexam cka-mock m1` | `cat ~/m1.txt` | Evidence only |
| [M02 · etcd snapshot](timed/02/question.txt) | `startexam cka-mock m2` | `cat ~/m2.txt` | Evidence only |
| [M03 · RBAC](timed/03/question.txt) | `startexam cka-mock m3` | `cat ~/m3.txt` | Live objects |
| [M04 · Helm render](timed/04/question.txt) | `startexam cka-mock m4` | `cat ~/m4.txt` | Helm and chart access |
| [M05 · Kustomize](timed/05/question.txt) | `startexam cka-mock m5` | `cat ~/m5.txt` | Local files |
| [M06 · Autoscaling](timed/06/question.txt) | `startexam cka-mock m6` | `cat ~/m6.txt` | Metrics needed |
| [M07 · NetworkPolicy](timed/07/question.txt) | `startexam cka-mock m7` | `cat ~/m7.txt` | Enforcement needed |
| [M08 · Retained volume](timed/08/question.txt) | `startexam cka-mock m8` | `cat ~/m8.txt` | Dummy PV, binding only |
| [M09 · Service repair](timed/09/question.txt) | `startexam cka-mock m9` | `cat ~/m9.txt` | Live objects |
| [M10 · Gateway](timed/10/question.txt) | `startexam cka-mock m10` | `cat ~/m10.txt` | Gateway or offline |
| [M11 · ReferenceGrant](timed/11/question.txt) | `startexam cka-mock m11` | `cat ~/m11.txt` | Gateway or offline |
| [M12 · Runtime](timed/12/question.txt) | `startexam cka-mock m12` | `cat ~/m12.txt` | Evidence only |
| [M13 · Shared logs](timed/13/question.txt) | `startexam cka-mock m13` | `cat ~/m13.txt` | Live objects |
| [M14 · Expansion](timed/14/question.txt) | `startexam cka-mock m14` | `cat ~/m14.txt` | Evidence only |
| [M15 · DNS](timed/15/question.txt) | `startexam cka-mock m15` | `cat ~/m15.txt` | Live objects |
| [M16 · Previous logs](timed/16/question.txt) | `startexam cka-mock m16` | `cat ~/m16.txt` | Metrics for CPU |

The launcher never breaks the control plane, stops a runtime or modifies default storage classes. For evidence cases write the procedure and compare your reasoning with the key. Case m8 creates a cluster-scoped PV named db-old with a fictitious driver. Never mount it. Cases m10 and m11 fall back to files if an accepted public GatewayClass and the v1 API are unavailable. A controller and working data path are needed for live results. Do not count unavailable checks as passed.

## Optional creator setup for automatic launch

You can use the playground commands immediately. To show the labs in your own Killercoda profile, follow the [creator setup](https://killercoda.com/creators/get-started).

1. Sign in to [Creator scenarios](https://killercoda.com/creator/scenarios) and add the GitHub repository `HimanM/cka-killercoda` on `main`. If you are a different owner, connect your fork. Follow the GitHub access and sync instructions shown there.
2. Keep the repository root as the source. The root `structure.json` lists four sets and twenty individual scenarios. Wait for sync and inspect the [creator debug view](https://killercoda.com/creator/debug) if any scenario is missing.
3. Open **Q15 · DNS egress** for a smoke test. Wait for the prompt. The background initializer installs the launcher and creates the starting state automatically. Skip the clone and installer in a native scenario.
4. Run `cat ~/q15.txt` and `kubectl -n pathlab get netpol`. You should see isolate, echo-in and probe-out. After completing the task, use **Check** or `verifyexam cka-mock q15`. Review `~/.cka-start/setup.log` if the question never appears.
5. For maintainers, edit `exam.py` and regenerate the scenario directories with `python3 build_scenarios.py`. Review the changes before pushing. Each scenario includes its own initializer and requires no GitHub token. The timed paper uses the clone workflow.

## Requirements and troubleshooting

- Use only disposable Kubernetes practice clusters. The launcher needs Python 3.8+, kubectl and permission to create the lab objects. Git is needed for cloning. No pip modules are required.
- Installation refuses to overwrite commands. Root installs under `/usr/local/bin`. For a non-root account use `export PATH="$HOME/.local/bin:$PATH"` if needed. From the clone you can also run `python3 exam.py start cka-mock q1` and `python3 exam.py verify cka-mock q1` without installing commands.
- For release exercises use Helm 3.19 or 4 and kubectl with Kustomize. If Helm is missing on Linux amd64 the release initializer downloads the [official Helm 4.0.5 archive](https://get.helm.sh/helm-v4.0.5-linux-amd64.tar.gz), verifies its [SHA-256](https://get.helm.sh/helm-v4.0.5-linux-amd64.tar.gz.sha256sum) and installs only the binary. Existing Helm installations are preserved.
- Keep the original context, namespaces and home directory. Existing namespaces or conflicting question files stop setup. Interrupted setup can leave partial resources. Use a new session for a clean retry. There is no automatic deletion. The launcher never edits node labels, static manifests, CNI configuration or etcd.
- Image pulls take time. Check `kubectl get pods -A` and describe a waiting Pod before starting the timer. Hostnames, DNS implementations, image access and network policy support vary between playgrounds.
- Local validation used a Kubernetes 1.37 API and simulated node assignment. The hosted creator sync and worker traffic require a live Killercoda session.

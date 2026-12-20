<img src="web/assets/cka.jpeg" alt="CKA Exam Exercises · astronaut cat beside the Kubernetes wheel" width="155" align="right">

# CKA practice on Killercoda · Edition 16

**[Start the labs on the himan-cka Killercoda profile](https://killercoda.com/himan-cka/)** · [Read the field guide](docs/CKA-Field-Guide-v16.pdf) · [Download the PDF](https://raw.githubusercontent.com/HimanM/cka-killercoda/main/docs/CKA-Field-Guide-v16.pdf)

Choose a question on the profile, wait for **Ready** and press **Start**. Setup runs automatically. Use **Check** to test your work, **Tip** for a clue and **Solution and commands** to see what to inspect and why. The solution includes the search phrase, result title and Ctrl+F term to use from [Kubernetes documentation](https://kubernetes.io/docs/).

[Browse the practice website](https://himanm.github.io/cka-killercoda/) · [All 403 questions](CATALOG.md) · [60 mock sets](SETS.md) · [Site deployment](web/README.md)

The site and guide are for preparation. In the exam VM use [Kubernetes documentation](https://kubernetes.io/docs/), the [Kubernetes blog](https://kubernetes.io/blog/), [Helm documentation](https://helm.sh/docs/) and [Gateway API documentation](https://gateway-api.sigs.k8s.io/). Skip external search results. Use additional documentation when supplied in the task’s Quick Reference. Check the [Linux Foundation rules](https://docs.linuxfoundation.org/tc-docs/certification/certification-resources-allowed) before exam day.

For Kustomize, search for [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/). Compare the rendered output with the base using `kubectl kustomize`. In P19 check both the selector and the Pod labels. P22 shows why a successful build can still miss the target.

## New two-node labs

Open one disposable session at a time. Page **525** of the 620-page PDF also launches these exercises without revealing the solutions.

| Lab | Open in Killercoda | Guide pages |
| --- | --- | --- |
| StatefulSet peer discovery and staged rollouts | [W22](https://killercoda.com/himan-cka/course/course-w/w22) [W23](https://killercoda.com/himan-cka/course/course-w/w23) | 453–454 |
| HTTP readiness, TCP liveness and startup timing | [W24](https://killercoda.com/himan-cka/course/course-w/w24) [W25](https://killercoda.com/himan-cka/course/course-w/w25) [W26](https://killercoda.com/himan-cka/course/course-w/w26) | 455–457 |
| Issue a client certificate, install a restricted kubeconfig and regenerate admin access | [A30](https://killercoda.com/himan-cka/course/course-a/a30) [A31](https://killercoda.com/himan-cka/course/course-a/a31) [A32](https://killercoda.com/himan-cka/course/course-a/a32) | 160–164 |
| Pod affinity and hard topology spread | [D18](https://killercoda.com/himan-cka/course/course-d/d18) [D19](https://killercoda.com/himan-cka/course/course-d/d19) | 491–492 |
| Deploy another scheduler and observe leader failover | [D20](https://killercoda.com/himan-cka/course/course-d/d20) [D21](https://killercoda.com/himan-cka/course/course-d/d21) | 493–495 |
| Two client-reported outages to diagnose independently | [J33](https://killercoda.com/himan-cka/course/course-j/j33) [J34](https://killercoda.com/himan-cka/course/course-j/j34) | 391–393 |
| Transfer leadership between three etcd voters | [T29](https://killercoda.com/himan-cka/course/course-t/t29) | 109 |

The identity exercises use a disposable cluster. A31 and A32 create a local learner account, so the default configuration goes under that user’s home. A32 grants administrative access in that exercise only. D20 supplies the scheduler image, permissions and deployment template. T29 has a separate training store on loopback. Keep the kubeadm member on port 2379 untouched.

## Guide navigation

| Start here | Pages | What to do |
| --- | --- | --- |
| Documentation search | 30 | Follow the **DOCS** link on each question. Use the page title if search results appear in another order. |
| API and etcd recovery | 48–49, 83–84 | Diagnose the storage check in T25 or restore a snapshot in T5. |
| Helm and Kustomize | 169–216 | Compare release history with live workloads and verify overlay targets. |
| Network troubleshooting | 323–402 | Trace DNS, Service routing, CNI and policy enforcement. |
| Pod placement | 468–500 | Practice selectors, affinity, anti-affinity, spread and scheduling. |
| Killercoda labs | 523–533 | The left panel is on page 524. Live sets are on 528 and written sets on 529–531. |
| Timed exam | 575–599 | Prepare the lab, start on page 577 and check answers from page 585. |
| YAML examples | 607–620 | Read fields in example output for command-based exercises. The excerpts are for inspection only. |

Choose **OPEN** beside a question ID in the PDF. Wait for **Ready**, start the task and select **Check** when finished. Expand **Tip** for a clue or **Solution and commands** for the worked answer. When a lesson has a **LAB** page, use its names, paths and starting state for the hosted exercise. Use the printed `startexam` command only for a manual playground session.

[Find any of the 403 IDs](CATALOG.md) · [Browse all 60 sets](SETS.md) · [Check the lab environment](ENVIRONMENTS.md) · [Open a generic playground](https://killercoda.com/playgrounds/scenario/cka) · [Creator setup](https://killercoda.com/creators/get-started)

## Two hosted examples

- **[L4a · Empty EndpointSlice](https://killercoda.com/himan-cka/course/incidents/l4a)** started on two Kubernetes 1.37.1 nodes with Cilium. After the Service selected the right Pod, the address appeared before the first successful HTTP request. Retry the request from the original client after reconciliation. The expected body is `ok`.
- **[B4 · API recovery](https://killercoda.com/himan-cka/course/course-b/b4)** runs in an isolated kind node. Check the endpoint in both manifests. The API can briefly reject readiness requests during restart. Wait for `kubectl get --raw=/readyz` to return `ok` before submitting.

Both tests failed verification before repair and passed through Check after repair. B4 was rerun inside the same hosted session after fixing the startup DNS check. Other combinations have varying test coverage.

## Native recovery labs

[T25](https://killercoda.com/himan-cka/course/course-t/t25) and [T11](https://killercoda.com/himan-cka/course/course-t/t11) now run on the actual two-node kubeadm playground. Start fresh, wait for setup, then use crictl on controlplane even if kubectl cannot connect. T25 temporarily moves the etcd manifest outside the watched directory. T11 stages an invalid startup flag and saves the original manifest. Grading requires the original data and a working API. Never run a host repair on a production system.

In the hosted T25 test, the API initially served a version response but failed its etcd readiness probe. Check rejected the attempt. After restoring the manifest, both nodes reported Ready, both readiness probes returned ok and Check completed the scenario. An old Ubuntu session keeps its original image. End it and open a fresh session.

All 29 standalone T exercises use **kubernetes-kubeadm-2nodes**. T1–T3 interrupt API service. T8 and T28 stop the worker kubelet. T15 models a lost client link. T4 and T23 start with a functioning cluster so you can take a live snapshot. T5 and T26 start with a snapshot and changed data. T13, T14 and T29 use separate loopback etcd members for quorum, quota and leader transfer. T17 and T19 stage client problems. Some tasks require evidence from a healthy service. Check the [matrix](ENVIRONMENTS.md) before starting.

After a restore, the API can show a stale mirror Pod from the snapshot. Check the real mount on controlplane. Run `crictl ps --name etcd`, then `crictl inspect CONTAINER_ID | grep -A 2 containerPath`. The container still uses /var/lib/etcd. Its hostPath should reference the new directory. Grading uses the running container, original object identity and a compacted old revision.

Host changes are for a disposable Killercoda session only. Setup checks the runtime, the two Ready nodes and the local kubeadm identity. Work on controlplane unless the question specifies ssh node01. Keep original files in /root/cka-recovery outside the watched manifest directory. Wait for Ready in the terminal even if kubectl fails. An early setup error is recorded in ~/.cka-start/setup.log. Reopen a fresh scenario for the next attempt.

All written reviews use a two-node Kubernetes shell. They remain explicitly labeled written checks and do not inject the described failures.

## Practice from the left panel

1. Pick a folder and an ID. The home screen contains groups only. The three incident folders cover L1–L23, L24–L33 and L34–L47. For a combined session use **Live mock sets** or **Written review sets**.
2. Open the introduction, wait for **Ready** and advance to the question. Setup runs once in the background. For a nested cluster run `source ~/fault/env` and confirm `kind-exam`. Read the lab-specific instructions below the PDF prompt. These specify the actual namespace, node names and limitations.
3. Open **Tip** for a clue or **Solution and commands** for a worked answer. These are expandable sections. Copy and edit commands before running them. If a panel is hidden, use `startexam tip L4a` or `startexam help L4a`. The help command prints the solution without applying it.
4. Solve the task and press **Check**. Use `verifyexam L4a` for feedback. A failing check leaves the attempt open. Wait for reconciliation and retry after the fix.

There are **403 individual IDs**. Use the exact code beside the question. Each ID has its own scenario with a left-hand question and a **Check** button. The generic CKA playground supports the same questions through the terminal.

## Start by ID in a CKA playground

Open a **fresh disposable** session. On the control plane, install once and leave the clone in place.

```bash
git clone --depth 1 https://github.com/HimanM/cka-killercoda.git
cd cka-killercoda
python3 exam.py install
cd ~
startexam inspect
```

Choose **one** ID. For example, this starts the broken Service from PDF lesson J6.

```bash
startexam J6
```

Check the displayed context and type `START` when prompted. Wait for initial Pods to pull images. Read the question, make the repair and verify.

```bash
cat ~/J6.txt
kubectl -n trace-one get pods,svc
verifyexam J6
```

Use `startexam list` to find IDs and `startexam sets` for set numbers. The earlier syntax `startexam cka-mock q1` and `starexam cka-mock 1` still works. Choose a new session to switch exercises. Reopening a question within the current attempt preserves your changes. For a fresh version use a new playground and clone again. There is no automatic reset or removal of prior lab data.

| Practice | How it works |
| --- | --- |
| 20 original mock tasks | `q1` through `q20`. Sets 1 through 4 cover placement, repairs, traffic and release management. Each has five separately graded steps. `startexam all` starts the original 20 together. Allow 110 minutes plus review. |
| 76 other practical tasks | Use the stock Kubernetes playground. Sets 53–60 combine four exercises. Set 57 requires Cilium. |
| 103 Kubernetes and file labs | These include Service selection, policy, crash, storage, Helm and scheduling work. Some grade local files or a controller-independent object. See the environment matrix. |
| 28 isolated kind labs | Use an Ubuntu 4GB Docker session. A new one- or two-node cluster is created for each attempt. Node changes are confined to these containers. |
| 35 Gateway labs | Use the one-node 4GB Kubernetes environment. Setup installs checksum-checked Envoy Gateway v1.10.1 and prepares the required objects. The controller, routes, certificates and proxy traffic are checked as appropriate. |
| 141 written standalone questions | Check a short decision or value. Sets 5–52 retain the original 286 written checkpoints, including the paper versions of some new standalone labs. Launch an individual ID outside a review set for the practical version. |

**All 92 L-series IDs now have standalone exercises.** The original written scenarios remain the reference. Some conditions are modeled with a quota, editable configuration or local traffic when the external provider is unavailable. Each lab describes which result is graded. The matrix distinguishes these cases.

For `X` and `L` pages, use the printed suffix, for example `X22a`, `X22b` or `L1a`. The timed paper has `m1` through `m16`. Its full [rubric](engine/answers/timed/M3.md) includes live checks beyond the verifier. In the mock chapter follow the global `q` ID. For example, the local label B1 in mock B means `q6`. The command `startexam B1` starts the standalone Flannel exercise.

## Left panel and Check button

A shell command cannot change the instructions of Killercoda’s generic playground. To get the native interface the repository owner connects this course once.

1. Follow [Get Started as a Creator](https://killercoda.com/creators/get-started). In Creator Repository choose `HimanM/cka-killercoda` and `main`. Use your own repository if you forked it.
2. Add the public deploy key shown by Killercoda under GitHub repository Settings → Deploy keys, with read-only access. Configure a push webhook with the payload URL, JSON content type and secret shown in Creator Repository. Keep the webhook secret out of chat and Git.
3. Open [Creator Scenarios](https://killercoda.com/creator/scenarios) and check synchronization. Use the repository root. The top-level `structure.json` includes individual tasks, sets, chapter groups and fault labs. Look at [creator debug](https://killercoda.com/creator/debug) for sync or startup issues.
4. Open a set or navigate to a chapter and select an ID. Wait for **Ready**, then advance from the introduction. Each step shows one question. Setup installs the launcher and prepares the attempt in the background. Skip the manual clone and `startexam` in this mode.
5. Solve the task and click **Check**. Each step calls its own verifier. Exit code 0 passes. A failure leaves the step available for another attempt. Use `verifyexam q1` or the printed ID for more detail. On setup failure use `tail -30 ~/.cka-start/setup.log`.

In a hosted scenario the initializer fetches main from this public repository. If maintaining a fork, change the clone URL in `engine/build_scenarios.py`, regenerate with `python3 engine/build_scenarios.py` and push the resulting files to your repository.

## Worked example of a written check

```bash
startexam A1
cat ~/A1.txt
vi ~/A1.answer
```

Write only `subjectAltName` on one line. Save, then use `verifyexam A1` or **Check**. Use exact spelling and case. In a set put each answer in its own file. [Short-answer key](engine/answers/decisions.md).

## One set or a whole attempt

```bash
startexam 3
cat ~/cka-questions.txt
cat ~/q11.txt
verifyexam q11
verifyexam 3
```

Run the checks after working. `verifyexam` checks every question in the current attempt. Set 4 uses `cd ~/cka-mock/release`. The setup includes the agent chart, starter values and earlier revisions for individual questions. File exercises use the specified paths. For relative files use your home directory unless a question names another folder. Use `alias k=kubectl` for the manual commands in the book.

**Worked keys** · [Placement](engine/answers/mock-a/README.md) · [Repairs](engine/answers/mock-b/README.md) · [Traffic](engine/answers/mock-c/README.md) · [Releases](engine/answers/mock-d/README.md) · [Timed paper](engine/answers/timed) · [Fault labs](engine/answers/faults.md)

## What runs on the hosted cluster

During one authenticated CKA session, the two Ready nodes were controlplane and node01 on Kubernetes 1.37.1, Ubuntu 24.04.5 and containerd 2.2.1. Only the worker accepted ordinary Pods. The Cilium 1.20.3 Helm release used VXLAN, cluster-pool IPAM and kube-proxy replacement. CoreDNS had two Pods. The default local-path class delayed binding and did not allow expansion. Metrics Server, GatewayClass and an IngressClass were absent. Helm 4.3.0, Kustomize 5.8.1 and Python 3.12.3 were installed. Use `startexam inspect` to check your own session.

- `B7` creates a namespace-scoped Cilium deny conflict. Repair the policy in cilium-drill. Leave the installed CNI intact.
- `B8` installs a disposable, incorrect Helm release in courier-lab for removal and replacement.
- `D6` can legitimately leave the second replica Pending. The grader inspects hard anti-affinity.
- A valid HPA does not prove that CPU metrics are available. Check actual runtime behavior separately. Ingress object validation can run without an ingress controller.
- `S3` and `m8` create a dummy cluster-scoped Retain PV, db-old, for binding only. Never mount this fixture. No live default storage class changes are needed.

## Isolated break-and-repair exercises

For any ID marked kind, use the corresponding native creator scenario, or a fresh Killercoda **Ubuntu 4GB** machine with system Docker, Linux amd64, Git, Python 3, curl, cgroup support and registry access. The host requires the system Docker daemon and a local Docker context. Use the same clone, installer and `cd ~` steps above. The standard CKA session I inspected had only about 2.2 GiB on its control plane. Use the dedicated image for these exercises.

```bash
startexam B1
source ~/fault/env
kubectl config current-context
cat ~/B1.txt
```

Wait for completion. The only expected context is `kind-exam`. Always run the source command in a new terminal. Use `verifyexam B1` when finished. In native mode skip the start command. End the disposable playground to discard the environment.

| ID | Initial condition |
| --- | --- |
| B1 | Primary CNI missing. Install the supplied pinned Flannel manifest. |
| B2 | The original Flannel DaemonSet was removed after a successful baseline. |
| B3 | Recover internal name resolution from a failing client. |
| B4 | API static Pod points to the wrong datastore port. |
| B5 | kube-proxy no longer covers the training node. |
| B6 | The scheduler manifest has been displaced. |

The initializer sets an isolated kubeconfig, verifies the fresh cluster identity and uses a separate Docker node. Downloads of kind, kubectl and the Flannel manifest are checksum-pinned. The node image is digest-pinned. Setup can take several minutes. The Flannel CIDR is 10.77.0.0/16. Do not run the repair commands against the outer Kubernetes cluster. Do not replace Cilium on the stock playground.

## Limits and maintenance

These are original practice problems. The checker measures specific conditions, sometimes using the book’s exact names, list shapes and formatting. Other valid solutions can require manual review. It does not award the certification provider’s score. Live behavior still needs separate proof. Keep the original namespace and account. A failed setup may leave a partial disposable lab. A fresh session is the cleanest retry.

The installer creates three commands in /usr/local/bin for root or ~/.local/bin otherwise. For a non-root account add `export PATH="$HOME/.local/bin:$PATH"` if needed. Without installation use `python3 exam.py start D6` or `python3 exam.py verify D6` from the clone. Helm exercises use the existing Helm installation or fetch a checksum-verified official Helm 4.0.5 binary on Linux amd64 when absent. No pip packages are required.

## Repository layout

| Location | Purpose |
| --- | --- |
| [engine](engine/) | Launcher implementation, grading, question data, answers, test fixtures and scenario generator |
| [docs](docs/) | Versioned field guides |
| [web](web/) | Static site generator, artwork, styles and [Pages setup](web/README.md) |
| [structure.json](structure.json) and course folders | Published Killercoda routes. Keep the existing folder names when regenerating tasks. |
| [exam.py](exam.py) | Stable command for manual installation and the hosted setup scripts |

## Testing and maintenance

Use the [release checklist](engine/README.md) to update the PDF, course, website and documentation links together. A stale guide index fails the site build.

Run `python3 engine/test_advanced.py` for grader regressions and `python3 engine/test_recovery.py` for recovery tests. The new lab definitions are in `engine/advanced.py`. Update `engine/answers/navigation.json` alongside question changes, then regenerate the hosted steps with `python3 engine/build_scenarios.py`.

The Edition 16 search paths were checked against the English Kubernetes Pagefind index and the corresponding documentation pages. Search ranking and content may change. Local tests included an issued Kubernetes client certificate, a restricted kubeconfig, kubeadm admin generation, two scheduler processes with simulated nodes, CoreDNS queries over TCP and UDP, and a real three-member training store. Worker behavior and end-to-end hosting for the new scenarios still need confirmation on Killercoda.

Run `python3 engine/test_course.py` for offline checks. It walks the published tree, validates launch images, step links, tip and solution blocks, checks shell syntax and tests written grading. Standalone overrides live in engine/practice.py, workload preparation and grading in workloads.py, recovery.py, native_control.py, secondary.py and packaging_labs.py, nested node labs in nodes.py and Gateway labs in gateway.py. The committed engine/answers/help.json supplies the same text to the generator and the CLI. After editing the registry or answers run `python3 engine/build_scenarios.py` then repeat the tests. Use a new throwaway environment for runtime testing.

The scenario format follows [Killercoda creator documentation](https://killercoda.com/creators). The hosted CKA inventory was checked directly. The offline checks do not prove all hosted behaviors. The full Docker and Gateway sequences require separate runtime validation. The local rootless Docker host lacked the cgroup delegation required by kind.


## Sampled exam checks

[Exam-checks.csv](Exam-checks.csv) records one randomly chosen step from every numbered set and one timed case. Reproduce the choices with Python random.Random(20261219), calling choice on each ordered step list from set 1 to set 60, then on the numbers 1 through 16. Each selected verifier rejected the initial state and accepted the solution. All 286 written answers were also submitted to their set graders. The local Kubernetes tests used real 1.37 API servers without worker nodes. In set 57 only the Cilium policy schema was installed. The local tests for sets 4 and 56 redirected scratch files into temporary directories.

In set 60 use the supplied BusyBox clients. Test tools/good, tools/wrong and shop/local before and after applying the ingress policy. Only the first should retain access. For J13 read the current server Pod IP. For N28 the supplied probe runs in catalog. Test DNS and HTTP independently.

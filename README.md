# CKA practice on Killercoda · Edition 10

[Find any PDF ID](CATALOG.md) · [Browse 60 sets](SETS.md) · [Open the CKA playground](https://killercoda.com/playgrounds/scenario/cka) · [Creator setup](https://killercoda.com/creators/get-started)

There are **388 individual IDs**. Use the exact code beside the question. Each ID has its own scenario with a left-hand question and a **Check** button. The generic CKA playground supports the same questions through the terminal.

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
| 76 other practical tasks | A specific object, file, release, request or binding is checked. Try `D6`, `N2`, `W3`, `X22a`, `X22b`, `P15`, `m9`, `B7` or `B8`. Starter resources and files are created when needed. Sets 53–60 combine four compatible practical tasks per session. Set 57 requires Cilium. |
| 286 written decisions | Each includes the original problem and a focused short-answer check. Sets 5 through 52 group these tasks. They test a key decision or value. They do not recreate the whole incident or prove a real repair. |
| 6 isolated fault labs | `B1` to `B6` require a fresh Ubuntu 4 GB Docker playground. They create a disposable kind cluster with real faults. See below. |

For `X` and `L` pages, use the printed suffix, for example `X22a`, `X22b` or `L1a`. The timed paper has `m1` through `m16`. Its full [rubric](answers/timed/M3.md) includes live checks beyond the verifier. In the mock chapter follow the global `q` ID. For example, the local label B1 in mock B means `q6`. The command `startexam B1` starts the standalone Flannel exercise.

## Left panel and Check button

A shell command cannot change the instructions of Killercoda’s generic playground. To get the native interface the repository owner connects this course once.

1. Follow [Get Started as a Creator](https://killercoda.com/creators/get-started). In Creator Repository choose `HimanM/cka-killercoda` and `main`. Use your own repository if you forked it.
2. Add the public deploy key shown by Killercoda under GitHub repository Settings → Deploy keys, with read-only access. Configure a push webhook with the payload URL, JSON content type and secret shown in Creator Repository. Keep the webhook secret out of chat and Git.
3. Open [Creator Scenarios](https://killercoda.com/creator/scenarios) and check synchronization. Use the repository root. The top-level `structure.json` includes individual tasks, sets, chapter groups and fault labs. Look at [creator debug](https://killercoda.com/creator/debug) for sync or startup issues.
4. Open a set or navigate to a chapter and select an ID. Wait for **Ready**, then advance from the introduction. Each step shows one question. Setup installs the launcher and prepares the attempt in the background. Skip the manual clone and `startexam` in this mode.
5. Solve the task and click **Check**. Each step calls its own verifier. Exit code 0 passes. A failure leaves the step available for another attempt. Use `verifyexam q1` or the printed ID for more detail. On setup failure use `tail -30 ~/.cka-start/setup.log`.

In a hosted scenario the initializer fetches main from this public repository. If maintaining a fork, change the clone URL in `build_scenarios.py`, regenerate with `python3 build_scenarios.py` and push the resulting files to your repository.

## Worked example of a written check

```bash
startexam L1a
cat ~/L1a.txt
vi ~/L1a.answer
```

Write only `2100m 700m` on one line. Save, then use `verifyexam L1a` or **Check**. Use exact spelling and case. In a set put each answer in its own file. [Short-answer key](answers/decisions.md).

## One set or a whole attempt

```bash
startexam 3
cat ~/cka-questions.txt
cat ~/q11.txt
verifyexam q11
verifyexam 3
```

Run the checks after working. `verifyexam` checks every question in the current attempt. Set 4 uses `cd ~/cka-mock/release`. The setup includes the agent chart, starter values and earlier revisions for individual questions. File exercises use the specified paths. For relative files use your home directory unless a question names another folder. Use `alias k=kubectl` for the manual commands in the book.

**Worked keys** · [Placement](answers/mock-a/README.md) · [Repairs](answers/mock-b/README.md) · [Traffic](answers/mock-c/README.md) · [Releases](answers/mock-d/README.md) · [Timed paper](answers/timed) · [Fault labs](answers/faults.md)

## What runs on the hosted cluster

During one authenticated CKA session, the two Ready nodes were controlplane and node01 on Kubernetes 1.37.1, Ubuntu 24.04.5 and containerd 2.2.1. Only the worker accepted ordinary Pods. The Cilium 1.20.3 Helm release used VXLAN, cluster-pool IPAM and kube-proxy replacement. CoreDNS had two Pods. The default local-path class delayed binding and did not allow expansion. Metrics Server, GatewayClass and an IngressClass were absent. Helm 4.3.0, Kustomize 5.8.1 and Python 3.12.3 were installed. Use `startexam inspect` to check your own session.

- `B7` creates a namespace-scoped Cilium deny conflict. Repair the policy in cilium-drill. Leave the installed CNI intact.
- `B8` installs a disposable, incorrect Helm release in courier-lab for removal and replacement.
- `D6` can legitimately leave the second replica Pending. The grader inspects hard anti-affinity.
- A valid HPA does not prove that CPU metrics are available. Check actual runtime behavior separately. Ingress object validation can run without an ingress controller.
- `S3` and `m8` create a dummy cluster-scoped Retain PV, db-old, for binding only. Never mount this fixture. No live default storage class changes are needed.

## Isolated break-and-repair exercises

Use the corresponding native creator scenario, or a fresh Killercoda **Ubuntu 4GB** machine with system Docker, Linux amd64, Git, Python 3, curl, cgroup support and registry access. Use the same clone, installer and `cd ~` steps above. The standard CKA session I inspected had only about 2.2 GiB on its control plane. Use the dedicated image for these exercises.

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
| B3 | Healthy DNS servers with broken Service selection. |
| B4 | API static Pod points to the wrong datastore port. |
| B5 | kube-proxy no longer covers the training node. |
| B6 | The scheduler manifest has been displaced. |

The initializer sets an isolated kubeconfig, verifies the fresh cluster identity and uses a separate Docker node. Downloads of kind, kubectl and the Flannel manifest are checksum-pinned. The node image is digest-pinned. Setup can take several minutes. The Flannel CIDR is 10.77.0.0/16. Do not run the repair commands against the outer Kubernetes cluster. Do not replace Cilium on the stock playground.

## Limits and maintenance

These are original practice problems. The checker measures specific conditions, sometimes using the book’s exact names, list shapes and formatting. Other valid solutions can require manual review. It does not award the certification provider’s score. Live behavior still needs separate proof. Keep the original namespace and account. A failed setup may leave a partial disposable lab. A fresh session is the cleanest retry.

The installer creates three commands in /usr/local/bin for root or ~/.local/bin otherwise. For a non-root account add `export PATH="$HOME/.local/bin:$PATH"` if needed. Without installation use `python3 exam.py start D6` or `python3 exam.py verify D6` from the clone. Helm exercises use the existing Helm installation or fetch a checksum-verified official Helm 4.0.5 binary on Linux amd64 when absent. No pip packages are required.

The scenario format follows [Killercoda creator documentation](https://killercoda.com/creators) and its [multi-step example](https://github.com/killercoda/scenario-examples/tree/main/kubernetes-2node-multi-step-verification). The hosted CKA inventory was checked directly. Course synchronization and the Docker fault sequence require separate hosted validation. The local rootless Docker host lacked the cgroup delegation required by kind.


[![CKA Practice — Kubernetes administration exercises, mock sets and field guide](docs/banner.png)](https://cka.himanm.com/)

<p align="center">
  <a href="https://cka.himanm.com/"><strong>Browse exercises</strong></a> &nbsp; · &nbsp;
  <a href="https://cka.himanm.com/sets/"><strong>Choose a mock set</strong></a> &nbsp; · &nbsp;
  <a href="https://killercoda.com/himan-cka/"><strong>Open Killercoda</strong></a> &nbsp; · &nbsp;
  <a href="https://cka.himanm.com/guide.pdf"><strong>Read the field guide</strong></a>
</p>

# Practice for the Certified Kubernetes Administrator exam

Pick a Kubernetes task, try it in a disposable cluster and check your work. Each exercise includes a hint, a worked solution, relevant documentation and YAML you can compare with your own output.

**First lab?** [Repair a broken Service in J6](https://killercoda.com/himan-cka/course/course-j/j6). Setup runs in the background. Read the question in the left panel while you wait for **Ready**, then press **Start**. After your repair, press **Check**. Open **Tip** for a clue or **Solution and commands** to see why the fix works.

## Choose a practice session

| Goal | Where to start |
| --- | --- |
| Follow a study plan | [Hands-on CKA roadmap](https://cka.himanm.com/roadmap/) covers all five domains and two timed runs. Mark tasks done on the roadmap or exercise pages. Progress stays in this browser. |
| Practice one skill | [Search 465 exercises](https://cka.himanm.com/) by ID, topic or keyword. |
| Work through several tasks | [Choose from 60 sets](https://cka.himanm.com/sets/). Sets 1–4 and 53–60 use live tasks. Sets 5–52 are written reviews. |
| Rehearse under time pressure | [Start the timed paper](https://cka.himanm.com/guide.pdf#page=635) and use the [16-case scoring guide](engine/answers/timed/M3.md) after your attempt. |
| Study offline | [Download edition 21](docs/CKA-Field-Guide-v21.pdf). Use the chapter index and the **OPEN**, **LAB** and **DOCS** links in the 678-page PDF. |

## Try a lab by topic

[B1](https://killercoda.com/himan-cka/course/course-b/b1) removes Cilium on a fresh two-node Killercoda cluster. Both nodes should show `NotReady` when setup finishes. Restore the release using the supplied chart and values. For a first Flannel installation, open [L24a](https://killercoda.com/himan-cka/course/network-labs/l24a) in its own isolated cluster.

| Topic | Exercise and solution | Start the lab |
| --- | --- | --- |
| Scheduling | [D6 · Spread replicas with required Pod anti-affinity](https://cka.himanm.com/exercises/D6/) | [Open D6](https://killercoda.com/himan-cka/course/course-d/d6) |
| Autoscaling | [W3 · Generate and edit a HorizontalPodAutoscaler](https://cka.himanm.com/exercises/W3/) | [Open W3](https://killercoda.com/himan-cka/course/course-w/w3) |
| Networking | [L4a · Diagnose an empty EndpointSlice](https://cka.himanm.com/exercises/L4a/) | [Open L4a](https://killercoda.com/himan-cka/course/incidents/l4a) |
| Kustomize | [P19 · Fix an immutable selector without replacing the Deployment](https://cka.himanm.com/exercises/P19/) | [Open P19](https://killercoda.com/himan-cka/course/course-p/p19) |
| Helm | [P21 · Roll back a failed release](https://cka.himanm.com/exercises/P21/) | [Open P21](https://killercoda.com/himan-cka/course/course-p/p21) |
| Operators | [P6 · Install a Book controller and verify reconciliation](https://cka.himanm.com/exercises/P6/) | [Open P6](https://killercoda.com/himan-cka/course/course-p/p6) |
| Control plane | [T25 · Diagnose an API server that cannot reach storage](https://cka.himanm.com/exercises/T25/) | [Open T25](https://killercoda.com/himan-cka/course/course-t/t25) |
| Recovery | [T5 · Restore an etcd snapshot into a fresh directory](https://cka.himanm.com/exercises/T5/) | [Open T5](https://killercoda.com/himan-cka/course/course-t/t5) |

## Practise multi-part tasks

[Open the 26-lab index](https://cka.himanm.com/guide.pdf#page=580). Start each exercise in a fresh session. Check the result before reading the worked solution.

| Exercises | Skills | Try a lab |
|---|---|---|
| F12–F15 | Metrics Server, field selection and reports | [Rank resource usage](https://cka.himanm.com/exercises/F12/) |
| A33–A35 | Service accounts, RBAC and a patch upgrade in an isolated kind cluster | [Upgrade the cluster](https://cka.himanm.com/exercises/A35/) |
| T34–T35 | Native control plane faults and etcd recovery | [Recover the API](https://cka.himanm.com/exercises/T35/) |
| W27–W35 | Configuration, manifests, rollouts and batch workloads | [Investigate a rollout](https://cka.himanm.com/exercises/W32/) |
| D22–D23 | Node placement and scheduling constraints | [Fix a DaemonSet](https://cka.himanm.com/exercises/D22/) |
| N29–N30 | Service access, port forwarding and DNS | [Compare DNS records](https://cka.himanm.com/exercises/N30/) |
| S14–S17 | Static provisioning, CSI expansion, shared mounts and binding | [Expand a claim](https://cka.himanm.com/exercises/S15/) |

## Investigate events, logs and storage

[Open the eight-lab index in the field guide](https://cka.himanm.com/guide.pdf#page=582). T31 and T32 cover two different kinds of history. A restarted container can have previous logs in the same Pod. A replacement Pod has a different UID, so T32 provides an archive of the original logs.

| Exercise and solution | Start the lab |
| --- | --- |
| [T30 · Compare scheduling events across namespaces](https://cka.himanm.com/exercises/T30/) | [Open T30](https://killercoda.com/himan-cka/course/course-t/t30) |
| [T31 · Find the previous error in a multi-container Pod](https://cka.himanm.com/exercises/T31/) | [Open T31](https://killercoda.com/himan-cka/course/course-t/t31) |
| [T32 · Trace a replaced Pod using archived evidence](https://cka.himanm.com/exercises/T32/) | [Open T32](https://killercoda.com/himan-cka/course/course-t/t32) |
| [T33 · Investigate a failed volume mount](https://cka.himanm.com/exercises/T33/) | [Open T33](https://killercoda.com/himan-cka/course/course-t/t33) |
| [S10 · Create a StorageClass and bind a claim on first use](https://cka.himanm.com/exercises/S10/) | [Open S10](https://killercoda.com/himan-cka/course/course-s/s10) |
| [S11 · Provide a node-local PV for a waiting claim](https://cka.himanm.com/exercises/S11/) | [Open S11](https://killercoda.com/himan-cka/course/course-s/s11) |
| [S12 · Resolve a capacity mismatch without losing data](https://cka.himanm.com/exercises/S12/) | [Open S12](https://killercoda.com/himan-cka/course/course-s/s12) |
| [S13 · Read saved data from a new Pod](https://cka.himanm.com/exercises/S13/) | [Open S13](https://killercoda.com/himan-cka/course/course-s/s13) |

S13 uses the local-path provisioner when available and a prepared local volume otherwise. Both variants check that the replacement reader can retrieve the original receipt.

> [!WARNING]
> Use a fresh disposable session for each attempt. Recovery exercises intentionally interrupt cluster services. For isolated kind labs, run `source ~/fault/env` in each terminal and confirm `kubectl config current-context` returns `kind-exam` before making changes.

## Run a question from the terminal

The hosted course prepares the lab automatically. For a manual attempt, open a [fresh CKA playground](https://killercoda.com/playgrounds/scenario/cka) and run these commands on the control plane. Keep the clone in place.

```bash
git clone --depth 1 https://github.com/HimanM/cka-killercoda.git
cd cka-killercoda
python3 exam.py install
cd ~
startexam inspect
startexam J6
```

Check the context, type `START` when prompted and read the task with `cat ~/J6.txt`. After your repair, run `verifyexam J6`.

<details>
<summary><strong>Terminal commands and troubleshooting</strong></summary>

| Command | Purpose |
| --- | --- |
| `startexam list` or `startexam sets` | Find an exercise ID or a set number. |
| `startexam tip J6` | Read a hint. |
| `startexam help J6` | Read the explanation and commands. |
| `startexam 1` | Start the placement mock in a fresh session. |
| `verifyexam q1` or `verifyexam 1` | Grade one task or the entire placement mock. |

Written tasks specify the exact values to save in `~/ID.answer`. For hosted setup failures, inspect `tail -30 ~/.cka-start/setup.log`. Check the [environment matrix](ENVIRONMENTS.md) before launching a task manually. Some labs require a single-node Gateway environment or an isolated Docker host.

</details>

## Study resources

- [Question index](CATALOG.md) · [Mock set index](SETS.md) · [Sampled verification results](Exam-checks.csv)
- [Placement answers](engine/answers/mock-a/) · [Workload repairs](engine/answers/mock-b/) · [Traffic](engine/answers/mock-c/) · [Release handoff](engine/answers/mock-d/) · [Fault labs](engine/answers/faults.md)
- [Exam resources](https://cka.himanm.com/docs/) · [Linux Foundation resource rules](https://docs.linuxfoundation.org/tc-docs/certification/certification-resources-allowed)

These are independent practice exercises. During the exam, use the resources permitted in the exam VM. The practice checker tests specific outcomes. Confirm runtime behavior separately.

---

**Contributing** · Follow the [release checklist](engine/README.md) to keep the course, [website](web/) and guide in sync. Killercoda uses the folder names in [structure.json](structure.json) for published lab URLs.

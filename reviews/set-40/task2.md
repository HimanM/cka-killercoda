## T9 · Separate scheduler and controller faults

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A Deployment requests three replicas. In case A no ReplicaSet exists. In case B three Pods exist but none has a node. Locate the failed stage and select a repair.

**Question**

Component to inspect for absent ReplicaSets, then for unassigned Pods with no scheduler events

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T9.answer`

Select **Check** after solving. For details run `verifyexam T9`. Read the prompt again with `cat ~/T9.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A Pending Pod with no scheduler events across many unrelated namespaces deserves a scheduler log and lease check. A precise FailedScheduling event is evidence the scheduler ran.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare desired replicas with actual Pods. No new Pods suggests a controller problem. Existing unbound Pods point toward scheduling. Verify a fresh scheduling decision after restoring the responsible component.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **cluster troubleshooting**. Choose [Troubleshooting Clusters](https://kubernetes.io/docs/tasks/debug/debug-cluster/), then use Ctrl+F for `Control Plane nodes`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T9.answer`

```plain
kube-controller-manager kube-scheduler
```{{copy}}

**Walk the ownership chain**

```bash
kubectl -n shop describe deploy web
kubectl -n shop get rs,pods -o wide
kubectl -n shop get events --sort-by=.metadata.creationTimestamp
kubectl -n kube-system get leases
kubectl -n kube-system get pods -o wide
```{{copy}}

Last evidence · What to investigate  

Deployment only · Check a paused rollout, observedGeneration and controller-manager leadership. A new ReplicaSet needs a functioning controller.  

ReplicaSet, no Pods · Describe the ReplicaSet. FailedCreate often gives the exact quota, policy or ServiceAccount error.  

Pod, no node · Read FailedScheduling. A hard affinity rule, PVC or oversized request can block a healthy scheduler.  

Node assigned · Follow kubelet events for sandbox, volume, image or container startup. The scheduler already chose a node.  

**Worked repair**

In case A the Deployment was intentionally paused during an update. The task authorizes resuming it. In case B all three Pods have a misspelled nodeSelector key. Compare node labels and edit the template on the owning Deployment.

```bash
kubectl -n shop rollout resume deploy/web
# Case B only
kubectl get nodes --show-labels
kubectl -n shop edit deploy web
kubectl -n shop rollout status deploy/web --timeout=90s
```{{copy}}

A Pending Pod with no scheduler events across many unrelated namespaces deserves a scheduler log and lease check. A precise FailedScheduling event is evidence the scheduler ran.

</details>

Terminal help: `startexam help T9`

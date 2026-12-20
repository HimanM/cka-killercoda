## T16 · When a Deployment has zero ready Pods

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

An application owner sees 0/2 Ready and blames image pull. Decide whether the evidence supports that conclusion. Find the furthest successful stage in reconciliation.

**Question**

First child kind below a Deployment, then event reason when it cannot create Pods

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T16.answer`

Select **Check** after solving. For details run `verifyexam T16`. Read the prompt again with `cat ~/T16.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

After repair expect an assigned node first. Image pulling, probes and endpoint readiness are later checks. Zero available replicas alone cannot distinguish these stages.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Use Events to distinguish image pull, scheduling, volume setup and probe failures. Each prevents readiness at a different stage. Check the next replacement Pod instead of relying on an old warning.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug pods**. Choose [Debug Pods](https://kubernetes.io/docs/tasks/debug/debug-application/debug-pods/), then use Ctrl+F for `Pending`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T16.answer`

```plain
ReplicaSet FailedCreate
```{{copy}}

**Capture the chain, then inspect the last object**

```bash
kubectl -n shop get deploy web
kubectl -n shop get rs -l app=web
kubectl -n shop get pods -l app=web -o wide
kubectl -n shop get events --sort-by=.metadata.creationTimestamp
kubectl -n shop get pods -l app=web \
  -o custom-columns=NAME:.metadata.name,NODE:.spec.nodeName
```{{copy}}

**Observed on a control plane with selected controllers**

The lab ran the Deployment and ReplicaSet controllers without a scheduler or workers. Applying F2 produced a ReplicaSet with two current replicas. Both Pods were Pending and their nodeName fields were empty.

Evidence · Conclusion  

ScalingReplicaSet · The Deployment controller observed the requested replica count.  

Two SuccessfulCreate events · The ReplicaSet controller created both Pods. Admission allowed them.  

No assigned node · A kubelet has no assigned Pod to pull an image for. An image diagnosis is premature.  

No FailedScheduling · Check scheduler presence, selected scheduler name, events, gates and available nodes.  

**Change one variable**

In a real cluster check kubectl get nodes, scheduler logs and lease ownership. If a scheduler is running, describe one Pod and follow the first concrete filter failure. If its static manifest is missing, restore the saved scheduler manifest on the correct control plane.

```bash
kubectl -n kube-system get lease kube-scheduler -o yaml
kubectl get nodes
kubectl -n shop describe pods -l app=web
```{{copy}}

After repair expect an assigned node first. Image pulling, probes and endpoint readiness are later checks. Zero available replicas alone cannot distinguish these stages.

</details>

Terminal help: `startexam help T16`

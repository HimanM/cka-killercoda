## D11 · Debug a Pod that cannot fit

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A three-replica application has one Pending Pod. The scheduler reports one untolerated taint, one affinity mismatch and one node with insufficient memory. The cluster has 6Gi of unused memory overall.

**Question**

Can the scheduler pool memory from different nodes? Give yes/no then the Pod resources field used for fit

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/D11.answer`

Select **Check** after solving. For details run `verifyexam D11`. Read the prompt again with `cat ~/D11.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Scheduling is a per-node decision. Free memory across incompatible nodes cannot be pooled. The counts in FailedScheduling may overlap when a node fails more than one filter.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare total requests with allocatable capacity after reservations and existing workloads. The scheduler uses requested resources even when current usage is low. Multiply the per-replica figure before deciding the workload fits.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **resource management containers**. Choose [Resource Management for Pods and Containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/), then use Ctrl+F for `requests`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/D11.answer`

```plain
no requests
```{{copy}}

**Build a per-node decision table**

```bash
kubectl -n shop get pods -o wide
kubectl -n shop describe pod front-pending
kubectl -n shop get deploy front -o yaml
kubectl get nodes -L pool,disk,kubernetes.io/hostname
kubectl describe node w3
kubectl -n shop get pvc
```{{copy}}

Candidate · Why it fails  

w1, 4Gi free · Has dedicated=system:NoSchedule. The workload has no authorization for system nodes.  

w2, 2Gi free · Has pool=slow. The hard nodeSelector requires pool=fast.  

w3, 600Mi unrequested · Matches pool=fast. Existing requests leave too little for a 700Mi Pod even if top looks quiet.  

**Choose a repair that preserves the task**

The Deployment was intended to request 500Mi for the main container and 50Mi for a logger. A typo sets the main request to 650Mi. Correct just that container. The revised 550Mi fits w3 if no additional scheduling constraint intervenes.

```bash
kubectl -n shop set resources deploy/front -c main --requests=memory=500Mi
kubectl -n shop rollout status deploy/front --timeout=120s
kubectl -n shop get pods -l app=front -o wide
```{{copy}}

If 650Mi was intentional, do not falsify the request. Make room on an eligible node or add capacity. Inspect ordinary init containers, restartable sidecars, Pod overhead, PV topology and the actual admitted Pod when your arithmetic differs from the event.

Scheduling is a per-node decision. Free memory across incompatible nodes cannot be pooled. The counts in FailedScheduling may overlap when a node fails more than one filter.

**Compare requests and limits in the same container**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
resources:
  requests:
    cpu: 200m
    memory: 64Mi
  limits:
    memory: 256Mi
```

</details>

Terminal help: `startexam help D11`

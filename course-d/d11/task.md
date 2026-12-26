**Written checkpoint.** No cluster resources are provisioned.

A `3`-replica application has one `Pending` Pod. Scheduler events report an untolerated taint on one node, an affinity mismatch on another, and insufficient memory on a third, even though `6Gi` of unused memory exists across the cluster. Identify whether the scheduler can pool memory across nodes and which Pod resource field it uses for fit.

### Question

Can the scheduler pool memory from different nodes? Give yes/no then the Pod resources field used for fit

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/D11.answer`.

Select **Check** when finished.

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
kubectl describe node node03
kubectl -n shop get pvc
```{{copy}}

Candidate · Why it fails  

node01, 4Gi free · Has dedicated=system:NoSchedule. The workload has no authorization for system nodes.  

node02, 2Gi free · Has pool=slow. The hard nodeSelector requires pool=fast.  

node03, 600Mi unrequested · Matches pool=fast. Existing requests leave too little for a 700Mi Pod even if top looks quiet.  

**Choose a repair that preserves the task**

The Deployment was intended to request 500Mi for the main container and 50Mi for a logger. A typo sets the main request to 650Mi. Correct just that container. The revised 550Mi fits node03 if no additional scheduling constraint intervenes.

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

Terminal help: startexam help D11

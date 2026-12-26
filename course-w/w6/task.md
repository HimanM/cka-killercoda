Create Pod `batch` in namespace `shop` with container `worker` using image `nginx:1.27`:
- Configure required node affinity (`requiredDuringSchedulingIgnoredDuringExecution`) matching label `disk=ssd`.
- Add a toleration for taint `dedicated=batch:NoSchedule`.
- Set resource requests to `100m` CPU and `64Mi` memory, and limits to `500m` CPU and `256Mi` memory.

Pod `batch` in namespace `shop` may remain `Pending` if no node matches the scheduling constraints.

Select **Check** when finished.

<details><summary>Tip</summary>

Toleration permits placement on a tainted node. It does not attract the Pod. A required rule restricts eligibility. Terms are alternatives, while expressions in one term must all match.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Evaluate each selector term separately. Terms are alternatives, expressions within one term are cumulative. Required rules filter candidates while preferred weights rank the survivors.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **assigning pods to nodes**. Choose [Assigning Pods to Nodes](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/), then use Ctrl+F for `node affinity`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**batch.yaml**

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: batch
  namespace: shop
spec:
  tolerations:
    - key: dedicated
      operator: Equal
      value: batch
      effect: NoSchedule
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
          - matchExpressions:
              - key: disk
                operator: In
                values:
                  - ssd
  containers:
    - name: worker
      image: nginx:1.27
      resources:
        requests:
          cpu: 100m
          memory: 64Mi
        limits:
          cpu: 500m
          memory: 256Mi
```{{copy}}

**Find the gate that rejected the work**

```bash
kubectl -n shop get limitrange,resourcequota
kubectl get nodes -L disk
kubectl apply -f batch.yaml
kubectl -n shop describe pod batch
```{{copy}}

An admission rejection may leave no Pod to describe. A Pending Pod with FailedScheduling passed admission. Look for additional taints, volume constraints and insufficient allocatable resources.

Toleration permits placement on a tainted node. It does not attract the Pod. A required rule restricts eligibility. Terms are alternatives, while expressions in one term must all match.

</details>

Terminal help: startexam help W6

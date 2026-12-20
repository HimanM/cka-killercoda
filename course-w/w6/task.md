## W6 · Combine placement and admission rules

Run a Pod only on nodes labelled disk=ssd and tolerate dedicated=batch:NoSchedule. The namespace requires explicit CPU and memory requests and limits.

Create batch using required affinity for disk=ssd, worker requests 100m and 64Mi, limits 500m and 256Mi. Pending is acceptable.

Select **Check** after solving. For details run `verifyexam W6`. Read the prompt again with `cat ~/W6.txt`. Verify runtime behavior separately.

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

Terminal help: `startexam help W6`

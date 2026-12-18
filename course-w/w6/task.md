## W6 · Combine placement and admission rules

Run a Pod only on nodes labelled disk=ssd and tolerate dedicated=batch:NoSchedule. The namespace requires explicit CPU and memory requests and limits.

Create batch using required affinity for disk=ssd, worker requests 100m and 64Mi, limits 500m and 256Mi. Pending is acceptable.

Select **Check** after solving. For details run `verifyexam W6`. Read the prompt again with `cat ~/W6.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Toleration permits placement on a tainted node. It does not attract the Pod. A required rule restricts eligibility. Terms are alternatives, while expressions in one term must all match.

</details>

<details><summary>Solution and commands</summary>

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

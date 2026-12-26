Create Pod `encoder` in namespace `shop` using required node affinity so it runs on a node with label `disk` equal to `ssd` or `nvme` and `lab.example/units` greater than `7` (at least `8`), or on any node with `pool=overflow`.

Create Pod `encoder` in namespace `shop` with two `nodeSelectorTerms` under `requiredDuringSchedulingIgnoredDuringExecution`; `Pending` is acceptable.

Select **Check** when finished.

<details><summary>Tip</summary>

Within one term, expressions mean AND. Separate terms mean OR. An additional nodeSelector applies to the entire result. If disk=ssd must always hold, do not leave an independent overflow alternative.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Evaluate each selector term separately. Terms are alternatives, expressions within one term are cumulative. Required rules filter candidates while preferred weights rank the survivors.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **assigning pods to nodes**. Choose [Assigning Pods to Nodes](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/), then use Ctrl+F for `node affinity`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**encoder.yaml**

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: encoder
  namespace: shop
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
          - matchExpressions:
              - key: disk
                operator: In
                values: ["ssd", "nvme"]
              - key: lab.example/units
                operator: Gt
                values: ["7"]
          - matchExpressions:
              - key: pool
                operator: In
                values: ["overflow"]
  containers:
    - name: encoder
      image: nginx:1.27
```{{copy}}

**Work the logic by hand**

Candidate · Result before taints and resource checks  

ssd, 8, main · Eligible through the first term. Both expressions match.  

nvme, 4, main · Ineligible. The disk matches but 4 is not greater than 7.  

hdd, 1, overflow · Eligible through the second term. The first term may fail.  

ssd, units absent · Fails the first term. A missing value cannot pass Gt.  

Within one term, expressions mean AND. Separate terms mean OR. An additional nodeSelector applies to the entire result. If disk=ssd must always hold, do not leave an independent overflow alternative.

</details>

Terminal help: startexam help D3

## D8 · Taints, tolerations and dedicated nodes

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Reserve w2 for batch work in a disposable lab. Existing general Pods may remain. A new batch Pod must run only on a batch node. Verify the rule without evicting existing Pods.

**Question**

Give the taint and the additional Pod field for selecting a dedicated node by exact labels

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/D8.answer`

Select **Check** after solving. For details run `verifyexam D8`. Read the prompt again with `cat ~/D8.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Exists ignores the value and must omit value. Equal must match the requested value. A toleration cannot override another unmatched taint or force the scheduler to select a particular node.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare key, value and effect with the taint on an otherwise eligible node. A toleration removes one exclusion but does not select the host or supply resources. Check the next scheduling event.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **taints tolerations**. Choose [Taints and Tolerations](https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/), then use Ctrl+F for `NoSchedule`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/D8.answer`

```plain
dedicated=batch:NoSchedule nodeSelector
```{{copy}}

**Apply the two halves deliberately**

```bash
kubectl describe node w2 | grep -A3 Taints
kubectl label node w2 pool=batch
kubectl taint node w2 dedicated=batch:NoSchedule
```{{copy}}

**dedicated.yaml**

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: dedicated
  namespace: shop
spec:
  nodeSelector:
    pool: batch
  tolerations:
    - key: dedicated
      operator: Equal
      value: batch
      effect: NoSchedule
  containers:
    - name: batch
      image: busybox:1.36
      command: ["sleep", "3600"]
```{{copy}}

Effect · What happens to an unmatched Pod  

NoSchedule · New placements are blocked. Existing Pods can remain.  

PreferNoSchedule · The scheduler tries to avoid this node when another choice is available.  

NoExecute · New placements are blocked and existing non-tolerating Pods can be evicted. tolerationSeconds can delay eviction for a matching toleration.  

**Verify and reverse only your lab changes**

```bash
kubectl apply -f dedicated.yaml
kubectl -n shop get pod dedicated -o wide
# After the exercise, only if you added both entries
kubectl taint node w2 dedicated=batch:NoSchedule-
kubectl label node w2 pool-
```{{copy}}

Exists ignores the value and must omit value. Equal must match the requested value. A toleration cannot override another unmatched taint or force the scheduler to select a particular node.

</details>

Terminal help: `startexam help D8`

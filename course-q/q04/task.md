## q4 · Placement

Add an Equal toleration to Deployment batch for dedicated=batch:NoSchedule. Do not create a taint.

Use Deployment Pod templates. Wait for cache to be scheduled before Q1. Do not change nodes.

Select **Check** after solving. For details run `verifyexam q4`. Read the prompt again with `cat ~/q4.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with verifyexam cka-mock 1. See K17 for the answer key and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare key, value and effect with the taint on an otherwise eligible node. A toleration removes one exclusion but does not select the host or supply resources. Check the next scheduling event.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **taints tolerations**. Choose [Taints and Tolerations](https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/), then use Ctrl+F for `NoSchedule`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Answer A4   Add one specific toleration

**batch-patch.yaml**

```yaml
spec:
  template:
    spec:
      tolerations:
        - key: dedicated
          operator: Equal
          value: batch
          effect: NoSchedule
```{{copy}}

```bash
kubectl -n place patch deploy batch --type=merge \
  --patch-file batch-patch.yaml
kubectl -n place get deploy batch -o yaml
kubectl -n place get deployments
kubectl -n place get pods -o wide
```{{copy}}

The task requests permission to run on a tainted node. Creating a new taint would affect other workloads and make the exercise less portable. A toleration can be valid even when there is no current taint.

</details>

Terminal help: `startexam help q4`

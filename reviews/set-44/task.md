## W8 · Set priority without forcing preemption

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Create a non-preempting PriorityClass for indexers. Its value must be one less than the highest existing non-system class. The current user-defined values are 1000 and 9000. Apply the class to shop/indexer.

**Question**

Required priority value and preemptionPolicy

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/W8.answer`

Select **Check** after solving. For details run `verifyexam W8`. Read the prompt again with `cat ~/W8.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Existing Pods retain their admitted priority. Look at newly created replicas. A patch under Deployment metadata or directly under Deployment spec will miss the Pod template.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the numeric priority and preemption policy independently. A high-priority Pod can move ahead in the queue without permission to evict a lower-priority Pod.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **priority preemption**. Choose [Pod Priority and Preemption](https://kubernetes.io/docs/concepts/scheduling-eviction/pod-priority-preemption/), then use Ctrl+F for `preemptionPolicy`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/W8.answer`

```plain
8999 Never
```{{copy}}

**Inspect the cluster-wide classes**

```bash
kubectl get priorityclass --sort-by=.value \
  -o custom-columns=NAME:.metadata.name,VALUE:.value,DEFAULT:.globalDefault
```{{copy}}

Exclude reserved system classes. With the stated values, 9000 - 1 gives 8999. A PriorityClass is cluster-scoped. Avoid making it a global default.

**priority.yaml**

```yaml
apiVersion: scheduling.k8s.io/v1
kind: PriorityClass
metadata:
  name: index-high
value: 8999
globalDefault: false
preemptionPolicy: Never
description: Queue indexers ahead of normal batch work
```{{copy}}

**Update the Pod template**

```bash
kubectl apply -f priority.yaml
kubectl -n shop patch deploy indexer --type=merge -p \
  '{"spec":{"template":{"spec":{"priorityClassName":"index-high"}}}}'
kubectl -n shop rollout status deploy/indexer --timeout=90s
kubectl -n shop get pod -l app=indexer \
  -o custom-columns=NAME:.metadata.name,PRIORITY:.spec.priority
```{{copy}}

A new Pod should have priority 8999. If the rollout stalls, inspect scheduling events. A non-preempting class improves queue order but cannot evict lower-priority Pods to make room.

**Distinguish priority from disruption budgets**

A PodDisruptionBudget limits voluntary evictions through the eviction API. It provides no placement preference. Priority also cannot make an incompatible affinity rule disappear.

Existing Pods retain their admitted priority. Look at newly created replicas. A patch under Deployment metadata or directly under Deployment spec will miss the Pod template.

</details>

Terminal help: `startexam help W8`

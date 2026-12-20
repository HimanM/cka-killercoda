## D10 · Remove one scheduling gate safely

Pod held in shop carries two scheduling gates. Remove only lab.example/approved. Preserve lab.example/capacity and explain why the Pod can still show SchedulingGated.

Pod held exists with both gates.

Select **Check** after solving. For details run `verifyexam D10`. Read the prompt again with `cat ~/D10.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

If the test operation fails, re-read the live list. An earlier update may have shifted the indices. When deleting multiple authorized entries by index, remove the highest index first.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect all gate names and identify the one the task authorizes you to release. Preserve the other controller’s gate and the Pod UID. A remaining gate can correctly keep the Pod unbound.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **scheduling gates**. Choose [Pod Scheduling Readiness](https://kubernetes.io/docs/concepts/scheduling-eviction/pod-scheduling-readiness/), then use Ctrl+F for `schedulingGates`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**held.yaml**

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: held
  namespace: shop
spec:
  schedulingGates:
    - name: lab.example/approved
    - name: lab.example/capacity
  containers:
    - name: test
      image: nginx:1.27
```{{copy}}

**Test the exact entry before removing it**

Create held.yaml only for a fresh exercise. On an existing Pod inspect the current list first. The sample has approved at array index zero.

```bash
kubectl -n shop get pod held -o jsonpath='{.spec.schedulingGates}'
kubectl -n shop patch pod held --type=json -p='[
  {"op":"test","path":"/spec/schedulingGates/0/name",
   "value":"lab.example/approved"},
  {"op":"remove","path":"/spec/schedulingGates/0"}
]'
kubectl -n shop get pod held -o jsonpath='{.spec.schedulingGates}{"\n"}'
kubectl -n shop describe pod held
```{{copy}}

**Interpret the final status**

The remaining capacity gate keeps the scheduler from considering this Pod. No node change is required. Gate names are set at creation. Once the Pod exists, gates can be removed but new gates cannot be added to that Pod.

If the test operation fails, re-read the live list. An earlier update may have shifted the indices. When deleting multiple authorized entries by index, remove the highest index first.

</details>

Terminal help: `startexam help D10`

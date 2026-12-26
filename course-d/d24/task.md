Ignore the built-in `system-*` `PriorityClass` objects and inspect the existing user-defined `PriorityClass` values.

- Create a new `PriorityClass` named `high-priority` with `globalDefault` set to `false` and a value exactly `1` lower than the highest existing user-defined `PriorityClass`.
- Update Deployment `report-generator` in namespace `priority-lab` to use `high-priority`.
- Verify that the updated Deployment rolls out with a `Ready` Pod running at the assigned priority.

Select **Check** when finished.

<details><summary>Tip</summary>

List all PriorityClasses first so you exclude built-in system classes before subtracting one from the highest remaining integer value.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare existing user-defined PriorityClass integers while excluding system-* classes before assigning priorityClassName on the Deployment template so the scheduler binds the Pod at the exact computed priority.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **pod priority preemption**. Choose [Pod Priority and Preemption](https://kubernetes.io/docs/concepts/scheduling-eviction/pod-priority-preemption/), then use Ctrl+F for `PriorityClass`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Inspect existing PriorityClasses**

```bash
kubectl get priorityclasses
```{{copy}}

Ignore entries prefixed with `system-`. Take the highest user-defined integer value and subtract `1` (for example `1000000 - 1 = 999999`).

**02   Create PriorityClass high-priority**

**high-priority.yaml**

```yaml
apiVersion: scheduling.k8s.io/v1
kind: PriorityClass
metadata:
  name: high-priority
value: 999999
globalDefault: false
description: High priority tier below frontend-high
```{{copy}}

```bash
kubectl apply -f high-priority.yaml
```{{copy}}

**03   Assign priorityClassName on the Deployment and verify**

```bash
kubectl -n priority-lab patch deployment report-generator --type=merge -p '{"spec":{"template":{"spec":{"priorityClassName":"high-priority"}}}}'
kubectl -n priority-lab rollout status deployment/report-generator
kubectl -n priority-lab get pods -o custom-columns=NAME:.metadata.name,CLASS:.spec.priorityClassName,PRIORITY:.spec.priority
```{{copy}}

</details>

Terminal help: startexam help D24

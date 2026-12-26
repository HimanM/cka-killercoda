**Namespace:** `place`

Find the node running Pod `cache` in namespace `place` and read its `kubernetes.io/hostname` label. Add a `nodeSelector` for that hostname to Deployment `index` in namespace `place`. Do not set `nodeName` or edit nodes.

Use Deployment Pod templates in namespace `place`. Wait for Pod `cache` to be scheduled before starting. Do not change nodes.

Select **Check** when finished.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with `verifyexam cka-mock 1` and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the node label value directly. The hostname label may differ from the node object name. With a selector the scheduler still checks resources and taints. Confirm the replacement Pod’s NODE column.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **assigning pods to nodes**. Choose [Assigning Pods to Nodes](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/), then use Ctrl+F for `nodeSelector`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Read the label, then merge a selector

Read the cache Pod’s node, then find that node’s hostname label. In the editor place nodeSelector under spec.template.spec. Replace worker01 with the label value you found.

```bash
alias k=kubectl
k -n place get pod cache -o wide
k get nodes -L kubernetes.io/hostname
k -n place edit deploy index
```{{copy}}

**insert under spec.template.spec**

```yaml
nodeSelector:
  kubernetes.io/hostname: worker01
```{{copy}}

Confirm the assigned node with k -n place get pods -o wide after the rollout.

</details>

Terminal help: startexam help q1

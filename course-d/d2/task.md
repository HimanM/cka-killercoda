## D2 · Node selectors and node labels

Place a new Pod named scanner in shop on a node with disk=ssd and tier=compute. The task explicitly authorizes labelling w2. Do not pin the Pod to a node name.

Create scanner with both required labels in its selector. Treat w2 as a hypothetical worker. Leave host labels alone. Pending is acceptable.

Select **Check** after solving. For details run `verifyexam D2`. Read the prompt again with `cat ~/D2.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Keep numeric-looking label values quoted. A selector such as generation with value "2" must be a string. Setting spec.nodeName bypasses normal scheduler placement and can break delayed volume binding.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the node label value directly. The hostname label may differ from the node object name. With a selector the scheduler still checks resources and taints. Confirm the replacement Pod’s NODE column.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **assigning pods to nodes**. Choose [Assigning Pods to Nodes](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/), then use Ctrl+F for `nodeSelector`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Inspect and label**

```bash
kubectl get nodes --show-labels
kubectl get nodes -l disk=ssd,tier=compute
kubectl label node w2 disk=ssd tier=compute
kubectl get node w2 -L disk,tier
```{{copy}}

The label command is for missing labels. If a key already has another value, investigate before overwriting it. Changing a node label affects other workloads. Skip the command if the task asks you to use existing labels.

**scanner.yaml**

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: scanner
  namespace: shop
spec:
  nodeSelector:
    disk: ssd
    tier: compute
  containers:
    - name: scanner
      image: busybox:1.36
      command: ["sleep", "3600"]
```{{copy}}

**Verify both eligibility and actual placement**

```bash
alias k=kubectl
k apply -f scanner.yaml
k -n shop get pod scanner -o wide
k -n shop describe pod scanner
k get nodes -L disk,tier
```{{copy}}

Both keys must match the same node. Another equally labelled worker is valid. If a particular hostname is required, read its kubernetes.io/hostname label value first. It can differ from the Node object name.

Keep numeric-looking label values quoted. A selector such as generation with value "2" must be a string. Setting spec.nodeName bypasses normal scheduler placement and can break delayed volume binding.

</details>

Terminal help: `startexam help D2`

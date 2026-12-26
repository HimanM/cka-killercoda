Extend DaemonSet `agent` in namespace `studio` to run on both nodes without modifying its selector or the control-plane taint.
- Add an `Exists` toleration for `node-role.kubernetes.io/control-plane` with effect `NoSchedule` to the existing DaemonSet.

Select **Check** when finished.

<details><summary>Tip</summary>

A DaemonSet can report every desired replica Ready while excluding an entire node from its desired count.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the number of eligible nodes with the machines that should run the agent. An explicit toleration can change eligibility without changing the node.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **daemonset**. Choose [DaemonSet](https://kubernetes.io/docs/concepts/workloads/controllers/daemonset/), then use Ctrl+F for `tolerations`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Identify the excluded node**

```bash
kubectl get nodes
kubectl describe nodes | grep Taints
kubectl -n studio get ds agent -o wide
kubectl -n studio get pods -o wide
kubectl -n studio edit ds agent
```{{copy}}

Add this list under spec.template.spec. Preserve any other tolerations. A broad toleration with no key would also admit unrelated taints.

**Pod template field**

```yaml
tolerations:
  - key: node-role.kubernetes.io/control-plane
    operator: Exists
    effect: NoSchedule
```{{copy}}

**02   Confirm both placements**

```bash
kubectl -n studio rollout status ds/agent
kubectl -n studio get ds agent
kubectl -n studio get pods -l app=agent -o wide
kubectl describe nodes | grep Taints
```{{copy}}

Desired, current and ready should all reach two. Compare node names to confirm that the two agent Pods cover separate machines. Other workloads remain subject to the taint.

</details>

Terminal help: startexam help D22

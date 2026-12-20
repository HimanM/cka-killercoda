## L13a · Missing agents and stalled initialization

Repair 19   /   A DaemonSet has a lower desired count than expected. One labeled worker has no agent.

Two nodes have pool=monitor. Make the agent DaemonSet cover both without changing either node. Retain its selector. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam L13a`. Read the prompt again with `cat ~/L13a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Check the control-plane taint.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare eligible nodes with desiredNumberScheduled. A missing toleration can exclude a node before a Pod exists. Fix the template and compare desired, current and ready counts.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **daemonset**. Choose [DaemonSet](https://kubernetes.io/docs/concepts/workloads/controllers/daemonset/), then use Ctrl+F for `taints`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
kubectl -n drill edit ds agent
```{{copy}}

Under spec.template.spec add

```yaml
tolerations:
- key: node-role.kubernetes.io/control-plane
  operator: Exists
  effect: NoSchedule
```{{copy}}

</details>

Terminal help: `startexam help L13a`

Both `exam-control-plane` and `exam-worker` have label `pool=monitor`, but DaemonSet `agent` in namespace `drill` schedules on only one node. Update DaemonSet `agent` so it covers both nodes without modifying either node or removing its `nodeSelector`.

Use cluster context `kind-exam` (environment file `~/fault/env`) with nodes `exam-control-plane` and `exam-worker`. Retain the `pool=monitor` selector on DaemonSet `agent`.

Select **Check** when finished.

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

Terminal help: startexam help L13a

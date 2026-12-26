Deployment `batch` in namespace `drill` uses PriorityClass `special` (`preemptionPolicy: Never`) and `nodeSelector` `disk=ssd`, yet stays `Pending` because node `exam-worker` has taint `dedicated=batch:NoSchedule`. Add only a precise toleration to Deployment `batch` so it schedules on `exam-worker`.

Use cluster context `kind-exam` (environment file `~/fault/env`) with nodes `exam-control-plane` and `exam-worker`. Keep label `disk=ssd`, taint `dedicated=batch:NoSchedule`, and existing scheduling requirements intact.

Select **Check** when finished.

<details><summary>Tip</summary>

Inspect both taints and placement requirements.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare key, value and effect with the taint on an otherwise eligible node. A toleration removes one exclusion but does not select the host or supply resources. Check the next scheduling event.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **taints tolerations**. Choose [Taints and Tolerations](https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/), then use Ctrl+F for `NoSchedule`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
kubectl -n drill edit deploy batch
kubectl -n drill rollout status deploy/batch
```{{copy}}

Under spec.template.spec add

```yaml
tolerations:
- key: dedicated
  operator: Equal
  value: batch
  effect: NoSchedule
```{{copy}}

</details>

Terminal help: startexam help L19b

## L2a · Scheduling filters and deliberate holds

Repair 03   /   Only w2 has disk=ssd. Its taint reads dedicated=batch:NoSchedule. A matching Deployment still cannot schedule.

exam-worker represents w2. Get the batch Deployment in drill running there. Keep disk=ssd, dedicated=batch:NoSchedule and the existing scheduling requirements. Add only a precise toleration. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam L2a`. Read the prompt again with `cat ~/L2a.txt`. Verify runtime behavior separately.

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

Terminal help: `startexam help L2a`

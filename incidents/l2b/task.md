Pod `job` in namespace `shop` has two scheduling gates: `queue.example/approved` and `queue.example/security`. Remove only `queue.example/approved` while preserving `queue.example/security` and the original Pod UID.

Keep `queue.example/security` in place so Pod `job` in namespace `shop` deliberately stays unscheduled.

Select **Check** when finished.

<details><summary>Tip</summary>

Check the order of schedulingGates first.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect all gate names and identify the one the task authorizes you to release. Preserve the other controller’s gate and the Pod UID. A remaining gate can correctly keep the Pod unbound.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **scheduling gates**. Choose [Pod Scheduling Readiness](https://kubernetes.io/docs/concepts/scheduling-eviction/pod-scheduling-readiness/), then use Ctrl+F for `schedulingGates`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n shop get pod job -o yaml
kubectl -n shop patch pod job --type=json -p='[{"op":"remove","path":"/spec/schedulingGates/0"}]'
```{{copy}}

**Identify a gate blocking scheduling**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  schedulingGates:
    - name: example.com/approved
```

</details>

Terminal help: startexam help L2b

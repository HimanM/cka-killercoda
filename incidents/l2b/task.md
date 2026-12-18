## L2b · Scheduling filters and deliberate holds

Repair 36   /   The queue controller has approved one of two scheduling gates. Let the job advance only past that gate.

Remove only queue.example/approved on shop/job. Preserve queue.example/security and the Pod UID. The remaining gate deliberately keeps this Pod unscheduled.

Select **Check** after solving. For details run `verifyexam L2b`. Read the prompt again with `cat ~/L2b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Check the order of schedulingGates first.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n shop get pod job -o yaml
kubectl -n shop patch pod job --type=json -p='[{"op":"remove","path":"/spec/schedulingGates/0"}]'
```{{copy}}

</details>

Terminal help: `startexam help L2b`

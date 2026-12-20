## X23b · Startup failures and blocked maintenance

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

B   A voluntary drain is blocked. Two replicas are healthy and the applicable budget requires two available. The task permits scaling to three temporarily.

**Question**

Current allowed voluntary disruptions and temporary target replica count

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X23b.answer`

Select **Check** after solving. For details run `verifyexam X23b`. Read the prompt again with `cat ~/X23b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The eviction budget applies to voluntary disruption. It cannot prevent an involuntary node outage. A scale command creates desired capacity and a readiness check proves usable capacity.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the PDB selector with currently Ready replicas. A zero disruptionsAllowed value means a voluntary eviction would violate the current budget. Restore capacity and recheck before draining.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **pod disruption budget**. Choose [Specifying a Disruption Budget for your Application](https://kubernetes.io/docs/tasks/run-application/configure-pdb/), then use Ctrl+F for `minAvailable`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X23b.answer`

```plain
0 3
```{{copy}}

**Answer B   Restore spare capacity**

```bash
alias k=kubectl
k -n shop get pdb -o wide
k -n shop describe pdb api
k -n shop scale deploy/api --replicas=3
k -n shop rollout status deploy/api
k -n shop get pdb api
```{{copy}}

Assume no HPA controls this workload. Confirm a third ready replica on an eligible host and at least one disruption allowed before retrying the authorized drain. After maintenance, restore the requested steady state.

The eviction budget applies to voluntary disruption. It cannot prevent an involuntary node outage. A scale command creates desired capacity and a readiness check proves usable capacity.

**Check how many disruptions are currently allowed**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  minAvailable: 2
status:
  currentHealthy: 2
  disruptionsAllowed: 0
```

</details>

Terminal help: `startexam help X23b`

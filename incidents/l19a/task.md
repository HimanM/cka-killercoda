## L19a · Drain blocked and high priority waiting

Repair 27   /   A drain reports a disruption budget violation. Two of three desired replicas are Ready and minAvailable is two.

In shop recover the unhealthy Deployment spare. Keep the three replicas across both workloads and the original PDB protecting app=web. A disruption must become possible. Do not drain the host.

Select **Check** after solving. For details run `verifyexam L19a`. Read the prompt again with `cat ~/L19a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Restore capacity without weakening the PDB.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the PDB selector with currently Ready replicas. A zero disruptionsAllowed value means a voluntary eviction would violate the current budget. Restore capacity and recheck before draining.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **pod disruption budget**. Choose [Specifying a Disruption Budget for your Application](https://kubernetes.io/docs/tasks/run-application/configure-pdb/), then use Ctrl+F for `minAvailable`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n shop edit deploy spare
kubectl -n shop get pdb
```{{copy}}

Remove only the impossible template nodeSelector.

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

Terminal help: `startexam help L19a`

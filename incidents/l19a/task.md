In namespace `shop`, PodDisruptionBudget `web` (`minAvailable: 2`) protects `app=web` across Deployments `primary` (`2` replicas) and `spare` (`1` replica), but Deployment `spare` cannot schedule so no disruptions are allowed. Recover Deployment `spare` so all `3` replicas are `Ready` and a disruption becomes possible.

Keep the `3` total replicas across Deployments `primary` and `spare` and preserve PodDisruptionBudget `web`. Do not drain the node.

Select **Check** when finished.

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

Terminal help: startexam help L19a

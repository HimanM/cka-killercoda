Deployment `web` in namespace `shop` runs `3` replicas matching label `app=web`. Create a `PodDisruptionBudget` named `web` in namespace `shop` that ensures at least `2` Pods remain available during voluntary disruptions.

Inspect the `PodDisruptionBudget` status without draining any node.

Select **Check** when finished.

<details><summary>Tip</summary>

A PDB limits voluntary disruptions through eviction. It does not prevent a node failure. --force does not bypass a PDB. Bypassing eviction can violate the requested availability.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the PDB selector with currently Ready replicas. A zero disruptionsAllowed value means a voluntary eviction would violate the current budget. Restore capacity and recheck before draining.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **pod disruption budget**. Choose [Specifying a Disruption Budget for your Application](https://kubernetes.io/docs/tasks/run-application/configure-pdb/), then use Ctrl+F for `minAvailable`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**budget.yaml**

```yaml
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: web
  namespace: shop
spec:
  minAvailable: 2
  selector:
    matchLabels:
      app: web
```{{copy}}

**Read the calculated allowance**

```bash
kubectl apply -f budget.yaml
kubectl -n shop get pdb web
kubectl -n shop describe pdb web
kubectl -n shop get pods -l app=web -o wide
kubectl -n shop get events --sort-by=.lastTimestamp
```{{copy}}

Healthy replicas · Expected behavior after status settles  

3 of 3 · One voluntary disruption can be allowed if no other eviction is in flight.  

2 of 3 · The budget has no spare healthy replica. A second eviction waits.  

1 of 3 · Availability is already below the desired minimum. Restore healthy capacity before draining further.  

**Worked recovery**

For example, a replacement may remain Pending if no worker has enough free memory. Restore capacity or fix the actual scheduling constraint. Wait for the replacement to become Ready, verify disruptionsAllowed and continue draining. No drain is required in this exercise.

A PDB limits voluntary disruptions through eviction. It does not prevent a node failure. --force does not bypass a PDB. Bypassing eviction can violate the requested availability.

</details>

Terminal help: startexam help W9

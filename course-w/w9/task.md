## W9 · Protect availability during a drain

Three healthy shop/web replicas share label app=web. Ensure at least two remain available during voluntary eviction. A maintenance drain then blocks. Diagnose why before forcing anything.

Create PDB web. Inspect the budget without draining this shared worker.

Select **Check** after solving. For details run `verifyexam W9`. Read the prompt again with `cat ~/W9.txt`. Verify runtime behavior separately.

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
kubectl get pods -A --field-selector spec.nodeName=w2
kubectl drain w2 --ignore-daemonsets
```{{copy}}

Healthy replicas · Expected behavior after status settles  

3 of 3 · One voluntary disruption can be allowed if no other eviction is in flight.  

2 of 3 · The budget has no spare healthy replica. A second eviction waits.  

1 of 3 · Availability is already below the desired minimum. Restore healthy capacity before draining further.  

**Worked recovery**

The first evicted Pod could not schedule elsewhere because the only other node lacked memory. Restore capacity or fix the actual scheduling constraint. Wait for the replacement to become Ready, verify disruptionsAllowed and continue draining. After maintenance verify node health, then uncordon w2.

A PDB limits voluntary disruptions through eviction. It does not prevent a node failure. --force does not bypass a PDB. Bypassing eviction can violate the requested availability.

</details>

Terminal help: `startexam help W9`

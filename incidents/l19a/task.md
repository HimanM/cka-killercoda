## L19a · Drain blocked and high priority waiting

Repair 27   /   A drain reports a disruption budget violation. Two of three desired replicas are Ready and minAvailable is two.

In shop recover the unhealthy Deployment spare. Keep the three replicas across both workloads and the original PDB protecting app=web. A disruption must become possible. Do not drain the host.

Select **Check** after solving. For details run `verifyexam L19a`. Read the prompt again with `cat ~/L19a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Restore capacity without weakening the PDB.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n shop edit deploy spare
kubectl -n shop get pdb
```{{copy}}

Remove only the impossible template nodeSelector.

</details>

Terminal help: `startexam help L19a`

## L18a · Argo CD packaging decisions

Repair 26   /   Release cd is deployed but the requested number of server replicas is missing. The team used an unrecognized values key.

Repair release cd in shop from ~/chart. Use the chart’s recognized key for three server replicas. Verify Helm state and Ready replicas.

Select **Check** after solving. For details run `verifyexam L18a`. Read the prompt again with `cat ~/L18a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect the values that the chart actually consumes.

</details>

<details><summary>Solution and commands</summary>

```bash
helm show values ~/chart
helm upgrade cd ~/chart -n shop --set server.replicas=3
kubectl -n shop rollout status deploy/server
```{{copy}}

</details>

Terminal help: `startexam help L18a`

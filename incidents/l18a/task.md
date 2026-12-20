## L18a · Argo CD packaging decisions

Repair 26   /   Release cd is deployed but the requested number of server replicas is missing. The team used an unrecognized values key.

Repair release cd in shop from ~/chart. Use the chart’s recognized key for three server replicas. Verify Helm state and Ready replicas.

Select **Check** after solving. For details run `verifyexam L18a`. Read the prompt again with `cat ~/L18a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect the values that the chart actually consumes.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare Helm history, the manifest of the attempted revision and the live Deployment. A rejected update can appear in history while the previous workload keeps running. Verify the intended release status and live image separately.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `revision`. The Kubernetes page covers the objects. Use helm help and the chart values for Helm syntax.

**Worked solution**

```bash
helm show values ~/chart
helm upgrade cd ~/chart -n shop --set server.replicas=3
kubectl -n shop rollout status deploy/server
```{{copy}}

</details>

Terminal help: `startexam help L18a`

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

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `revision`. Confirm the Helm version and inspect the supplied chart values.

[helm history](https://helm.sh/docs/helm/helm_history/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
helm show values ~/chart
helm upgrade cd ~/chart -n shop --set server.replicas=3
kubectl -n shop rollout status deploy/server
```{{copy}}

**Compare the rendered Deployment with release history**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  replicas: 2
  template:
    spec:
      containers:
        - name: nginx
          image: nginx:1.28
```

</details>

Terminal help: `startexam help L18a`

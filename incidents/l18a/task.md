Helm release `cd` in namespace `shop` was installed from `~/chart` with an unrecognized values key, leaving `1` server replica. Upgrade release `cd` using the chart's recognized key so `3` replicas of Deployment `server` are `Ready`.

Inspect `~/chart/values.yaml` and `~/chart/templates` for the recognized replica key and verify the Helm release state.

Select **Check** when finished.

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

Terminal help: startexam help L18a

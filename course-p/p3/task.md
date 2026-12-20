## P3 · Repair a failed Helm revision

An upgrade of scout in tools selected a nonexistent image tag. Restore the known good revision 3 and preserve the release. A similarly named release exists in dev.

In tools, restore scout revision 3 via Helm rollback. Preserve both Deployment UIDs and the untouched dev release. Check grades Helm history and the live template. Inspect Pod readiness separately.

Select **Check** after solving. For details run `verifyexam P3`. Read the prompt again with `cat ~/P3.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Check the namespace and revision before rollback.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare Helm history, the manifest of the attempted revision and the live Deployment. A rejected update can appear in history while the previous workload keeps running. Verify the intended release status and live image separately.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `revision`. Confirm the Helm version and inspect the supplied chart values.

[helm rollback](https://helm.sh/docs/helm/helm_rollback/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
helm list -A --filter '^scout$'
helm history scout -n tools
helm get manifest scout -n tools --revision 3 | grep image
helm rollback scout 3 -n tools
helm history scout -n tools
kubectl -n tools rollout status deploy/scout
```{{copy}}

Revision 3 requests nginx:1.28. Rollback creates a new revision. Leave dev unchanged.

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

Terminal help: `startexam help P3`

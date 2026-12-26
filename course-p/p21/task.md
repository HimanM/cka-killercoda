Helm release `pilot` in namespace `flight` already has revision `1` (`~/cka-mock/release/agent`, `nginx:1.28`, `2` replicas, selector `app=pilot`) and a failed revision `2` from `~/cka-mock/release/bad`.
- Roll back release `pilot` in namespace `flight` to revision `1`.
- Upgrade `pilot` to image tag `1.29` using `~/cka-mock/release/agent` while preserving the Deployment UID, `app=pilot` selector, and `2` replicas.

Work from `~/cka-mock/release` in namespace `flight`; do not uninstall release `pilot`.

Select **Check** when finished.

<details><summary>Tip</summary>

Recover the last good release first. Then use the chart with its original selector.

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
cd ~/cka-mock/release
helm history pilot -n flight
helm rollback pilot 1 -n flight
helm upgrade pilot ./agent -n flight --reuse-values --set-string image.tag=1.29
helm history pilot -n flight
kubectl -n flight rollout status deploy/pilot
```{{copy}}

Check that the original Deployment still has two replicas. A replacement Deployment fails the identity check.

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

Terminal help: startexam help P21

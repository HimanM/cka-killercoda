Render the Helm chart `~/cka-mock/release/agent` using values file `~/cka-mock/release/lab.yaml` for release `metrics` in namespace `ops`. Override replicas to `3` and set image tag `1.29`. Save the rendered manifest to `/tmp/metrics.yaml` and do not install a release.

Work with `~/cka-mock/release` and save the rendered manifest to `/tmp/metrics.yaml`. Verify namespace `ops`, `3` replicas, and image `nginx:1.29`.

Select **Check** when finished.

<details><summary>Tip</summary>

diff returns status 1 when differences exist. In a timed task that can be the intended result. Status 2 indicates an error. Keep manifests on standard output and diagnostics separate.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect chart values, then the rendered Deployment. A client flag or chart version alone cannot prove the final replica count or image. Compare the release manifest with the running template. Use helm help for client-specific flags.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `replicas`. Confirm the Helm version and inspect the supplied chart values.

[helm template](https://helm.sh/docs/helm/helm_template/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Apply values in order**

```bash
cd ~/cka-mock/release
helm lint ./agent -f lab.yaml
helm template metrics ./agent -n ops -f lab.yaml \
  --set replicas=3 --set-string image.tag=1.29 > /tmp/metrics.yaml
grep -E 'namespace:|replicas:|image:' /tmp/metrics.yaml
kubectl apply --dry-run=server -f /tmp/metrics.yaml
```{{copy}}

Expect `ops`, three replicas, and `nginx:1.29`. A chart can ignore a value it never references. Always inspect the rendered object.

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

Terminal help: startexam help X11a

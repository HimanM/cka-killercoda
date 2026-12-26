Helm release `pilot` is already installed in namespace `flight` from `~/cka-mock/release/agent` (`2` replicas, `nginx:1.28`, selector `app=pilot`). Chart `~/cka-mock/release/bad` changes both the selector and Pod template label to `app=changed`.
- Trigger the failed upgrade of `pilot` in namespace `flight` to image tag `1.29` using `~/cka-mock/release/bad`.
- Keep the live Deployment on `nginx:1.28` with `2` replicas and its original UID and selector, and leave the failed revision in Helm history for inspection.

Work from `~/cka-mock/release` using charts `./agent` and `./bad` in namespace `flight`.

Select **Check** when finished.

<details><summary>Tip</summary>

The client preview cannot test whether a live selector is immutable.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare Helm history, the manifest of the attempted revision and the live Deployment. A rejected update can appear in history while the previous workload keeps running. Verify the intended release status and live image separately.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `revision`. Confirm the Helm version and inspect the supplied chart values.

[helm get manifest](https://helm.sh/docs/helm/helm_get_manifest/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
cd ~/cka-mock/release
diff -u agent/templates/deploy.yaml bad/templates/deploy.yaml
helm upgrade pilot ./bad -n flight --reuse-values --set-string image.tag=1.29
helm history pilot -n flight
helm get manifest pilot -n flight --revision 2 | grep image
kubectl -n flight get deploy pilot -o wide
```{{copy}}

The upgrade should fail on spec.selector. Revision 2 records the attempted image. The live Deployment still requests 1.28. Stop here for this exercise.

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

Terminal help: startexam help P20

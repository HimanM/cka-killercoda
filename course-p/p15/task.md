Using the local Helm chart `~/cka-mock/release/agent` and values file `~/cka-mock/release/lab.yaml`, install release `pilot` in namespace `ops` with `2` replicas and image `nginx:1.28`.
- Upgrade release `pilot` in namespace `ops` to image `nginx:1.29` without referencing `lab.yaml` during the upgrade.
- Preserve the `2` replicas.

Work from `~/cka-mock/release` and advance release `pilot` to revision `2`.

Select **Check** when finished.

<details><summary>Tip</summary>

The test release reached revision two with two desired replicas on both clients. The workerless API could not verify readiness. When changing chart versions, review changed defaults and obsolete keys before reusing values.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect chart values, then the rendered Deployment. A client flag or chart version alone cannot prove the final replica count or image. Compare the release manifest with the running template. Use helm help for client-specific flags.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `replicas`. Confirm the Helm version and inspect the supplied chart values.

[helm upgrade](https://helm.sh/docs/helm/helm_upgrade/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
cd ~/cka-mock/release
```{{copy}}

**Establish a known release**

```bash
helm install pilot ./agent -n ops --create-namespace \
  -f lab.yaml --set-string image.tag=1.28
helm get values pilot -n ops
helm get manifest pilot -n ops | grep -E 'replicas:|image:'
```{{copy}}

The chart defaults to one replica. The installation saved a user override of two. The following previews differ by one flag. Run both before changing the release.

**Compare the actual output**

```bash
helm upgrade pilot ./agent -n ops --set-string image.tag=1.29 \
  --dry-run=client | grep -E 'replicas:|image:'
helm upgrade pilot ./agent -n ops --set-string image.tag=1.29 \
  --reuse-values --dry-run=client | grep -E 'replicas:|image:'
```{{copy}}

Flags on this chart · Helm 3.19.0 and 4.0.5 results  

New tag only · One replica, nginx:1.29. The new override left the earlier replica value out.  

New tag and --reuse-values · Two replicas, nginx:1.29. This preview meets both requirements.  

New tag and --reset-values · One replica, nginx:1.29. The chart default was used for replicas.  

**Apply the winning version**

```bash
helm upgrade pilot ./agent -n ops --reuse-values \
  --set-string image.tag=1.29
helm history pilot -n ops
k -n ops get deploy pilot -o wide
k -n ops rollout status deploy/pilot --timeout=90s
```{{copy}}

The test release reached revision two with two desired replicas on both clients. The workerless API could not verify readiness. When changing chart versions, review changed defaults and obsolete keys before reusing values.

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

Terminal help: startexam help P15

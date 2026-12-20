## m5 · Timed case 05

In 05, use the supplied base directory to create overlays/prod for prod with four replicas and nginx:1.28. Render to /tmp/prod.yaml. Keep the base intact.

Work from ~/cka-mock/05. Leave the supplied base unchanged. Use cd ~/cka-mock/05 and record checksums of both base files before editing.

Select **Check** after solving. For details run `verifyexam m5`. Read the prompt again with `cat ~/m5.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

If you cannot identify the next check after a few minutes, flag the task. Record the specific command you want to run on return.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Choose the overlay directory as the build target. Point resources at the base relative to the overlay file. Redirect only the rendered YAML and compare its namespace, replicas and image against the base.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kustomization**. Choose [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/), then use Ctrl+F for `images`.

[kubectl kustomize](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_kustomize/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
cd ~/cka-mock/05
```{{copy}}

**05   Render a four-replica overlay**

From 05, record checksums for both base files. Save the following as overlays/prod/kustomization.yaml.

```bash
sha256sum base/*.yaml > /tmp/base.sha256
mkdir -p overlays/prod
```{{copy}}

**overlays/prod/kustomization.yaml**

```yaml
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
namespace: prod
resources:
  - ../../base
replicas:
  - name: web
    count: 4
images:
  - name: nginx
    newTag: "1.28"
```{{copy}}

```bash
kubectl kustomize overlays/prod > /tmp/prod.yaml
grep -E 'namespace:|replicas:|image:' /tmp/prod.yaml
sha256sum -c /tmp/base.sha256
```{{copy}}

</details>

Terminal help: `startexam help m5`

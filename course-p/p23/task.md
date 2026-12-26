Using the Kustomize base under `~/cka-mock/05/base`, build overlay `vault` at `~/cka-mock/05/vault` without modifying `base`:
- Set namespace `dev` and `namePrefix` `demo-`.
- Configure `secretGenerator` for Secret `login` with key `password` (`lab-only`, no trailing newline), retaining the generated hash suffix.
- Set environment variable `DB_PASSWORD` on container `nginx` from key `password` of Secret `login`.

Work from `~/cka-mock/05`; evaluation renders overlay `vault` without applying it.

Select **Check** when finished.

<details><summary>Tip</summary>

Use an unprefixed reference. Kustomize rewrites it to the generated Secret name.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Trace the generated name and the consuming reference together. The hash changes when the input bytes change. Inspect the Pod template to prove it refers to this output.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **managing secrets kustomize**. Choose [Managing Secrets using Kustomize](https://kubernetes.io/docs/tasks/configmap-secret/managing-secret-using-kustomize/), then use Ctrl+F for `secretGenerator`.

[kubectl kustomize](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_kustomize/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
cd ~/cka-mock/05
mkdir vault
umask 077
printf %s lab-only > vault/password
```{{copy}}

Save vault/kustomization.yaml

```yaml
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
namespace: dev
namePrefix: demo-
resources:
  - ../base
secretGenerator:
  - name: login
    files:
      - password
patches:
  - path: inject-patch.yaml
```{{copy}}

Save vault/inject-patch.yaml

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
  namespace: shop
spec:
  template:
    spec:
      containers:
        - name: nginx
          env:
            - name: DB_PASSWORD
              valueFrom:
                secretKeyRef:
                  name: login
                  key: password
```{{copy}}

```bash
kubectl apply --dry-run=server -k vault
```{{copy}}

The input file name becomes the Secret key. Use the literal `lab-only` value. Compare the generated name with secretKeyRef.name without printing the encoded value.

```bash
kubectl kustomize vault | grep -E 'name: demo-login-|key: password'
```{{copy}}

</details>

Terminal help: startexam help P23

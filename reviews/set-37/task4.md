**Written checkpoint.** No cluster resources are provisioned.

Using the Kustomize base under `~/cka-mock/05/base`, build overlay `vault` at `~/cka-mock/05/vault` for namespace `dev`:
- Set `namePrefix` to `demo-` and configure `secretGenerator` for Secret `login` with key `password` (`lab-only`, no trailing newline), retaining the generated hash suffix.
- Set environment variable `DB_PASSWORD` on container `nginx` from key `password` of Secret `login`.

### Question

Kustomize generator key followed by the Pod key for referencing one generated Secret key

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/P23.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

Match the two names. Change the password file value and render again. The suffix changes in both places. The patch matches shop before the overlay sets dev. Keep real secrets out of Git.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Trace the generated name and the consuming reference together. The hash changes when the input bytes change. Inspect the Pod template to prove it refers to this output.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **managing secrets kustomize**. Choose [Managing Secrets using Kustomize](https://kubernetes.io/docs/tasks/configmap-secret/managing-secret-using-kustomize/), then use Ctrl+F for `secretGenerator`.

[kubectl kustomize](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_kustomize/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/P23.answer`

```plain
secretGenerator secretKeyRef
```{{copy}}

**01   Create the files under vault beside base**

```bash
mkdir vault
umask 077
printf %s lab-only > vault/password
```{{copy}}

**vault/kustomization.yaml**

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

**vault/inject-patch.yaml**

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

**02   Compare the generated name and reference**

```bash
alias k=kubectl
k kustomize vault | grep 'name: demo-login-'
k apply --dry-run=server -k vault
```{{copy}}

Match the two names. Change the password file value and render again. The suffix changes in both places. The patch matches shop before the overlay sets dev. Keep real secrets out of Git.

</details>

Terminal help: startexam help P23

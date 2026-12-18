## P23 · Generate a Secret and update the right Pod

From the P4 base, set DB_PASSWORD on nginx in dev. Use a generated Secret and keep its reference current.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Kustomize generator key followed by the Pod key for referencing one generated Secret key

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/P23.answer`

Select **Check** after solving. For details run `verifyexam P23`. Read the prompt again with `cat ~/P23.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Match the two names. Change the dummy password and render again. The suffix changes in both places. The patch matches shop before the overlay sets dev. Keep real secrets out of Git.

</details>

<details><summary>Solution and commands</summary>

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

Match the two names. Change the dummy password and render again. The suffix changes in both places. The patch matches shop before the overlay sets dev. Keep real secrets out of Git.

</details>

Terminal help: `startexam help P23`

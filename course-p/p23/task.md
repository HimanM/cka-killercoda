## P23 · Generate a Secret and update the right Pod

From the P4 base, set DB_PASSWORD on nginx in dev. Use a generated Secret and keep its reference current.

Use ~/cka-mock/05. Build vault for dev. Generate login from password with dummy content lab-only and no newline. Prefix names with demo- and retain the hash. Check renders the overlay without applying it.

Select **Check** after solving. For details run `verifyexam P23`. Read the prompt again with `cat ~/P23.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use an unprefixed reference. Kustomize rewrites it to the generated Secret name.

</details>

<details><summary>Solution and commands</summary>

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

</details>

Terminal help: `startexam help P23`

Using the Kustomize base under `~/cka-mock/05/base`, build an overlay at `~/cka-mock/05/west` without modifying `base`:
- Produce Deployment `west-web` and a matching Service `west-web` in namespace `dev`, keeping selector `app=web` on both.
- Add label `team=orders` to the Pod template without altering selectors.
- Generate ConfigMap `flags` with `COLOR=blue` and import it via `envFrom` on container `nginx`.
- Populate environment variable `HOST` on container `nginx` from the final Service name using a Kustomize replacement.

Work from `~/cka-mock/05` and build overlay `west` with `COLOR=blue`, `envFrom`, and a `replacements` rule setting `HOST` from the final Service name.

Select **Check** when finished.

<details><summary>Tip</summary>

Set HOST by replacement after prefixing. Keep the selector stable and use the generated ConfigMap name.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

A prefix changes the Service name. The replacement supplies that final value to HOST. Check that the Service selector still matches the Pod labels and that both resources have the intended namespace.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kustomization**. Choose [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/), then use Ctrl+F for `namePrefix`.

[kubectl kustomize](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_kustomize/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
cd ~/cka-mock/05
```{{copy}}

**01   Prepare a separate directory**

```bash
mkdir west
ls base
vi west/service.yaml
vi west/env.yaml
```{{copy}}

Save the following two files. The original identity is web in shop. The overlay in `west` transforms the namespace and prefix. Use an isolated dev namespace with no other app=web backends.

**west/service.yaml**

```yaml
apiVersion: v1
kind: Service
metadata:
  name: web
  namespace: shop
spec:
  selector:
    app: web
  ports:
    - port: 80
      targetPort: 80
```{{copy}}

**west/env.yaml   /   patch**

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
            - name: HOST
              value: placeholder
          envFrom:
            - configMapRef:
                name: flags
```{{copy}}

env.yaml is a patch. List it under patches, not resources. The existing container name determines which item is merged. HOST is an ordinary string. The `west/kustomization.yaml` file below replaces it with the final Service name.

Complete the overlay with these settings.



```bash
cd ~/cka-mock/05
```{{copy}}

**west/kustomization.yaml**

```yaml
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
namespace: dev
namePrefix: west-
resources:
  - ../base
  - service.yaml
patches:
  - path: env.yaml
configMapGenerator:
  - name: flags
    literals:
      - COLOR=blue
labels:
  - pairs:
      team: orders
    includeTemplates: true
    includeSelectors: false
replacements:
  - source:
      kind: Service
      name: web
      fieldPath: metadata.name
    targets:
      - select:
          kind: Deployment
          name: web
        fieldPaths:
          - spec.template.spec.containers.[name=nginx].env.[name=HOST].value
```{{copy}}

```bash
alias k=kubectl
k kustomize west > /tmp/blue.yaml
grep -E 'west-|team:|app:|COLOR|HOST|placeholder' /tmp/blue.yaml
k apply --dry-run=server -k west
```{{copy}}

Expect HOST to contain west-web and the envFrom reference to match the generated name. The lab rendered west-flags-9cf89bh562. The name suffix depends on the input and tool version. The word placeholder should be gone.

The prefix transformer handles recognized Kubernetes name references. A free-form string needs an explicit replacement. The named list selectors in fieldPaths keep this patch independent of container order.

</details>

Terminal help: startexam help P17

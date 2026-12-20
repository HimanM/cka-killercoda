## P18 · Replace a value after adding a prefix

Finish P17. Render the final Service name into the HOST variable without hard-coding west-web in the patch. Generate COLOR=blue and preserve the existing Service and Deployment selectors.

Work from ~/cka-mock/05. Complete the west overlay and save /tmp/blue.yaml.

Select **Check** after solving. For details run `verifyexam P18`. Read the prompt again with `cat ~/P18.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The prefix transformer handles recognized Kubernetes name references. A free-form string needs an explicit replacement. The named list selectors in fieldPaths keep this patch independent of container order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the final prefixed name of the source and the exact target field. A replacement should carry the generated value through the build. Check the rendered reference instead of assuming a literal survived.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kustomization**. Choose [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/), then use Ctrl+F for `replacements`.

[kubectl kustomize](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_kustomize/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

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

Terminal help: `startexam help P18`

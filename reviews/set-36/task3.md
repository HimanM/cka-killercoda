**Written checkpoint.** No cluster resources are provisioned.

In Kustomize overlay `overlays/prod`, set a `256Mi` memory limit on container `nginx` even if another sidecar container is added to `base` later. Compare a named strategic merge patch with a positional JSON patch that verifies the target container name.

### Question

Which merge key identifies the right container independently of its index? Give key and value

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/P11.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

JSON patch add on an existing map key replaces its value. If limits already contains cpu, add the memory child directly. Avoid discarding the other limit.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Merge by container name so a sidecar cannot move the target. A positional JSON patch should test the name before changing the array item. Confirm the limit and the existing CPU request under the same container.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kustomization**. Choose [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/), then use Ctrl+F for `patches`.

[kubectl kustomize](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_kustomize/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/P11.answer`

```plain
name nginx
```{{copy}}

**Preferred answer for this Deployment**

Extend the existing `resources` block in `overlays/prod`. Keep requests.cpu and add limits.memory as a sibling. Render and inspect every container. The merge uses name nginx, so a sidecar inserted above it does not alter the target.

**resources fragment**

```yaml
resources:
  requests:
    cpu: 200m
  limits:
    memory: 256Mi
```{{copy}}

**Alternative when the task specifies JSON patch**

Append this entry to the existing patches list after the existing patch. In this example resources already exists and limits is absent. A test operation stops the patch if the selected position contains a different name.

**patch list item**

```yaml
- target:
    group: apps
    version: v1
    kind: Deployment
    name: web
  patch: |-
    - op: test
      path: /spec/template/spec/containers/0/name
      value: nginx
    - op: add
      path: /spec/template/spec/containers/0/resources/limits
      value:
        memory: 256Mi
```{{copy}}

```bash
kubectl kustomize overlays/prod > /tmp/final.yaml
kubectl apply --dry-run=server -f /tmp/final.yaml
kubectl diff -k overlays/prod
```{{copy}}

Exit code 1 from kubectl diff means there are differences. A value greater than 1 indicates an error. Check the diff for unintended changes before using apply -k.

JSON patch add on an existing map key replaces its value. If limits already contains cpu, add the memory child directly. Avoid discarding the other limit.

</details>

Terminal help: startexam help P11

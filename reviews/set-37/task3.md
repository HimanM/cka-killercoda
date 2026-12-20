## P22 · A patch succeeds without matching anything

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

In kustomize/overlays/miss the production overlay should set a 256Mi memory limit on nginx. Its CPU request must stay at 200m. The build and server dry run both succeed. Find the missing limit without editing the base.

**Question**

Name of the container to match, CPU request and final memory limit

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/P22.answer`

Select **Check** after solving. For details run `verifyexam P22`. Read the prompt again with `cat ~/P22.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Here the first patch adds resources and leaves limits absent. Check that nginx gained only the memory limit. The JSON test guards a matched container position. It cannot guarantee that the outer target matched a resource.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

A successful build can match zero objects. Match the original Deployment name, group and version. Compare the nginx resources before and after the repair. The CPU request proves that the earlier patch still ran.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kustomization**. Choose [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/), then use Ctrl+F for `patches`.

[kubectl kustomize](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_kustomize/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/P22.answer`

```plain
nginx 200m 256Mi
```{{copy}}

**01   Read the final resource, including container names**

```bash
alias k=kubectl
k kustomize overlays/miss > /tmp/before.yaml
k apply --dry-run=server -k overlays/miss
grep -A 24 'containers:' /tmp/before.yaml
cat overlays/miss/kustomization.yaml
```{{copy}}

The replicas entry names web correctly. The second item under patches targets a Deployment named typo. That optional target matches zero objects. The test operation inside it never runs. This valid Deployment has no requested limit.

**02   Change only the target under patches**

```bash
vi overlays/miss/kustomization.yaml
```{{copy}}

**Corrected second entry under patches**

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

**03   Verify the intended difference**

```bash
alias k=kubectl
k kustomize overlays/miss > /tmp/after.yaml
diff -u /tmp/before.yaml /tmp/after.yaml
k apply --dry-run=server -k overlays/miss
```{{copy}}

Here the first patch adds resources and leaves limits absent. Check that nginx gained only the memory limit. The JSON test guards a matched container position. It cannot guarantee that the outer target matched a resource.

</details>

Terminal help: `startexam help P22`

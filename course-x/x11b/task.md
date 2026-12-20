## X11b · Render Helm and Kustomize under time pressure

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

B   The guarded overlay should keep the production replica count and image, then add one memory limit. Show the exact delta and the effective ConfigMap name. Do not modify the base.

**Question**

Should the guarded overlay change the image? Give yes/no and the new memory limit

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X11b.answer`

Select **Check** after solving. For details run `verifyexam X11b`. Read the prompt again with `cat ~/X11b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

diff returns status 1 when differences exist. In a timed task that can be the intended result. Status 2 indicates an error. Keep manifests on standard output and diagnostics separate.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect the resource identity and the patch target. A successful build can match zero objects. Compare the rendered container, selector and replicas, then check immutable fields before applying.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kustomization**. Choose [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/), then use Ctrl+F for `patches`.

[kubectl kustomize](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_kustomize/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X11b.answer`

```plain
no 256Mi
```{{copy}}

Copy the P5 overlay with cp -r overlays/prod overlays/guarded. Append the JSON patch item from P11 to the guarded copy’s patches list. Render both variants.

**Answer B   Compare rendered output**

```bash
kubectl kustomize overlays/prod > /tmp/prod.out
kubectl kustomize overlays/guarded > /tmp/guarded.out
diff -u /tmp/prod.out /tmp/guarded.out
grep -nE 'memory:|runtime-|replicas:|image:' /tmp/guarded.out
kubectl apply --dry-run=server -k overlays/guarded
```{{copy}}

Expect four replicas and nginx:1.28. Compare the generated ConfigMap name with the Pod template’s configMapRef. Inspect the original container name before trusting a positional patch.

diff returns status 1 when differences exist. In a timed task that can be the intended result. Status 2 indicates an error. Keep manifests on standard output and diagnostics separate.

**Test the list entry before applying a positional patch**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
- op: test
  path: /spec/template/spec/containers/0/name
  value: nginx
- op: add
  path: /spec/template/spec/containers/0/resources/limits
  value:
    memory: 256Mi
```

</details>

Terminal help: `startexam help X11b`

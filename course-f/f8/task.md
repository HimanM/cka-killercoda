## F8 · Change one field and preserve the rest

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Label the intended worker, record the owner of web and change only a container image. Decide between a named edit and a patch before you type.

**Question**

Which metadata list links the child to its controller, then which kubectl two-word operation changes an image by container name?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/F8.answer`

Select **Check** after solving. For details run `verifyexam F8`. Read the prompt again with `cat ~/F8.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use --overwrite only after checking the existing value. Save static Pod backups outside the watched directory.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect the live collection and its merge key first. Strategic merge can address a named container. A merge patch replaces arrays, so compare the before and after list to protect siblings.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl patch**. Choose [Update API Objects in Place Using kubectl patch](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/update-api-object-kubectl-patch/), then use Ctrl+F for `strategic`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/F8.answer`

```plain
ownerReferences set image
```{{copy}}

**01   Inspect ownership and selectors**

```bash
alias k=kubectl
k get nodes -L disk
k -n shop get deploy web -o yaml
k -n shop get pods --show-labels
k -n shop get events --sort-by=.metadata.creationTimestamp
```{{copy}}

When directed, apply a node label and Deployment annotation. An annotation is metadata for people or tools. A selector reads labels. A label added only to a managed Pod can disappear on replacement.

```bash
alias k=kubectl
k label node w2 disk=ssd
k -n shop annotate deploy web owner=platform
k -n shop set image deploy/web nginx=nginx:1.28
k -n shop rollout status deploy/web
```{{copy}}

**02   Inspect files before applying**

```bash
cp web.yaml web.before.yaml
vi web.yaml
diff -u web.before.yaml web.yaml
k apply --dry-run=server --validate=strict -f web.yaml
k diff -f web.yaml
```{{copy}}

Use a maintained manifest or a clean generated draft. An exported live object often includes status, generated fields and version metadata. A diff exit of 1 denotes differences. Investigate errors before applying. A task asking for a file ends before live modification.

Method · Good fit  

Strategic merge · Patch a built-in container by its name when the schema defines a merge key. A custom resource generally lacks support.  

JSON merge · Replace a simple map value. An array supplied in a merge patch replaces the array.  

JSON Patch · Target a precise path. Use a test operation before relying on an array index. Escape / as ~1 and ~ as ~0 inside a path component.  

Use --overwrite only after checking the existing value. Save static Pod backups outside the watched directory.

**Read object identity before editing a draft**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: web
  namespace: shop
spec:
  containers:
    - name: web
      image: nginx:1.27
```

</details>

Terminal help: `startexam help F8`

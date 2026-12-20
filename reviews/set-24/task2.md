## L23a · The base image survives an overlay

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 43   /   A dev overlay should emit west-web in dev using nginx:1.29. It still emits shop and nginx:1.27.

**Question**

Give the desired namePrefix, namespace and newTag

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L23a.answer`

Select **Check** after solving. For details run `verifyexam L23a`. Read the prompt again with `cat ~/L23a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the image name in the base with the images entry. Use the image repository as the match and quote the new tag. Render the overlay and check both the namespace and the final image.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kustomization**. Choose [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/), then use Ctrl+F for `images`.

[kubectl kustomize](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_kustomize/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L23a.answer`

```plain
west- dev 1.29
```{{copy}}

```bash
alias k=kubectl
k kustomize base > /tmp/base.yaml
k kustomize west > /tmp/west.yaml
diff -u /tmp/base.yaml /tmp/west.yaml
vi west/kustomization.yaml
```{{copy}}

Select the intended overlay directory. Set namespace to dev and namePrefix to west-. Under images use name nginx and newTag "1.29". The image match uses the repository name. Inspect the generated Deployment and Service, then repeat the base render to prove it stayed unchanged.

A kubeconfig namespace is a client default. Set the Kustomization namespace when the rendered file itself must contain that field.

</details>

Terminal help: `startexam help L23a`

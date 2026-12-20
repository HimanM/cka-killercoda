## q19 · Release handoff

Create drill/audit using ../base. Set namespace audit, prefix audit- and three replicas. Render to /tmp/audit.yaml. Keep nginx:1.29. Do not create the overlay namespace or modify the live release.

Work from ~/cka-mock/release. Use the starter chart there. Use a fresh lab for a new attempt.

`cd ~/cka-mock/release`

Select **Check** after solving. For details run `verifyexam q19`. Read the prompt again with `cat ~/q19.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with verifyexam cka-mock 4. See K17 for the answer key and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Reference the base directory. The replicas transformer matches the original resource name. Render both trees and compare the namespace, replica count and prefix while checking that the image stayed unchanged.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kustomization**. Choose [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/), then use Ctrl+F for `replicas`.

[kubectl kustomize](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_kustomize/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

04   A separate overlay

**drill/audit/kustomization.yaml**

```yaml
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
namespace: audit
namePrefix: audit-
resources:
  - ../base
replicas:
  - name: beacon
    count: 3
```{{copy}}

```bash
alias k=kubectl
k kustomize drill/audit > /tmp/audit.yaml
grep -E 'namespace:|name:|replicas:|image:' /tmp/audit.yaml
k kustomize drill/base | grep -E 'namespace:|replicas:'
```{{copy}}

Expect audit-beacon, namespace audit, three replicas and nginx:1.29. The base remains in release-lab with two. A render requires no audit namespace.

</details>

Terminal help: `startexam help q19`

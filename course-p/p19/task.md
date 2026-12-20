## P19 · A harmless label breaks an upgrade

Install the P18 overlay on a disposable cluster. Change COLOR to green. A second edit sets includeSelectors to true and the Deployment update fails. Keep the original Deployment UID and preserve team=orders on its Pods.

Use ~/cka-mock/05. The blue version is already installed. The west overlay now contains green and an invalid selector change. Repair the overlay and apply it. Keep the existing Deployment and original Service selector.

Select **Check** after solving. For details run `verifyexam P19`. Read the prompt again with `cat ~/P19.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Read the selector in the live object and compare it with the invalid dry run.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the live selector with the rendered one. With includeTemplates true and includeSelectors false, the Pod template gains team=orders while the Deployment and Service keep app=web. A change to COLOR should change the generated name and the Pod reference together.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kustomization**. Choose [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/), then use Ctrl+F for `includeSelectors`.

[kubectl kustomize](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_kustomize/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
cd ~/cka-mock/05
kubectl -n dev get deploy west-web -o yaml
kubectl apply --dry-run=server -k west
vi west/kustomization.yaml
kubectl apply --dry-run=server -k west
kubectl apply -k west
kubectl -n dev get deploy,cm,svc
```{{copy}}

The first dry run should fail. Keep COLOR=green. Set includeSelectors to false and keep includeTemplates true. Confirm the new ConfigMap reference and unchanged Deployment UID.

**west/kustomization.yaml · keep the other fields**

```yaml
labels:
  - pairs:
      team: orders
    includeTemplates: true
    includeSelectors: false
```{{copy}}

Compare these fields before and after applying. The UID stays fixed. The Pod template points to a new ConfigMap containing COLOR=green.

```bash
kubectl -n dev get deploy west-web -o jsonpath='{.metadata.uid}'
kubectl -n dev get svc west-web -o jsonpath='{.spec.selector}'
kubectl -n dev describe deploy west-web
```{{copy}}

</details>

Terminal help: `startexam help P19`

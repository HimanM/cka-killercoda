Deployment `west-web` and Service `west-web` from the `blue` release are already installed in namespace `dev`. Overlay `~/cka-mock/05/west` now sets `COLOR=green` and introduces an invalid selector change.
- Repair `~/cka-mock/05/west` and apply it so `COLOR=green` is active without replacing Deployment `west-web` or changing the Service selector.
- Preserve the existing Deployment UID, selector `app=web`, and Pod template label `team=orders`.

Work from `~/cka-mock/05` and apply the repaired `west` overlay to namespace `dev`.

Select **Check** when finished.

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

Terminal help: startexam help P19

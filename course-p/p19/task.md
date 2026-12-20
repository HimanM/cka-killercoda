## P19 · A harmless label breaks an upgrade

Install the P18 overlay on a disposable cluster. Change COLOR to green. A second edit sets includeSelectors to true and the Deployment update fails. Keep the original Deployment UID and preserve team=orders on its Pods.

Use ~/cka-mock/05. The blue version is already installed. The west overlay now contains green and an invalid selector change. Repair the overlay and apply it. Keep the existing Deployment and original Service selector.

Select **Check** after solving. For details run `verifyexam P19`. Read the prompt again with `cat ~/P19.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Read the selector in the live object and compare it with the invalid dry run.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect the resource identity and the patch target. A successful build can match zero objects. Compare the rendered container, selector and replicas, then check immutable fields before applying.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **kustomization**. Choose [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/), then use Ctrl+F for `patches`.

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

</details>

Terminal help: `startexam help P19`

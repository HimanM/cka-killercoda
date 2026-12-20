## L17a · Discovery and reconciliation fail differently

Repair 25   /   A newly installed kind reports no matches even though a CRD with that plural exists.

Repair ~/widget.yaml using discovery and create shop/blue. Keep the installed CRD.

Select **Check** after solving. For details run `verifyexam L17a`. Read the prompt again with `cat ~/L17a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Discover the served version before editing.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare group, served version and kind with API discovery. A missing mapping is earlier than reconciliation. Wait for the definition to be Established before retrying the custom object.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **custom resource definitions**. Choose [Extend the Kubernetes API with CustomResourceDefinitions](https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/), then use Ctrl+F for `served`.

**Worked solution**

```bash
kubectl api-resources --api-group=training.example
vi ~/widget.yaml
kubectl create -f ~/widget.yaml
```{{copy}}

Use training.example/v1.

</details>

Terminal help: `startexam help L17a`

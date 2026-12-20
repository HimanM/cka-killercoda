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

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **custom resource definitions**. Choose [Extend the Kubernetes API with CustomResourceDefinitions](https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/), then use Ctrl+F for `served`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl api-resources --api-group=training.example
vi ~/widget.yaml
kubectl create -f ~/widget.yaml
```{{copy}}

Use training.example/v1.

**Check the served version and CRD establishment**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  versions:
    - name: v1
      served: true
      storage: true
status:
  conditions:
    - type: Established
      status: "True"
```

</details>

Terminal help: `startexam help L17a`

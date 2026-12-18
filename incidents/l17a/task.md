## L17a · Discovery and reconciliation fail differently

Repair 25   /   A newly installed kind reports no matches even though a CRD with that plural exists.

Repair ~/widget.yaml using discovery and create shop/blue. Keep the installed CRD.

Select **Check** after solving. For details run `verifyexam L17a`. Read the prompt again with `cat ~/L17a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Discover the served version before editing.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl api-resources --api-group=training.example
vi ~/widget.yaml
kubectl create -f ~/widget.yaml
```{{copy}}

Use training.example/v1.

</details>

Terminal help: `startexam help L17a`

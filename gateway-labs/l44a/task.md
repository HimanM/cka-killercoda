## L44a · Find the controller outside kube-system

Gateway 21   /   There is no Gateway controller in kube-system. Locate it without modifying the cluster.

Save the controller namespace and Deployment name separated by a space in ~/controller. Make no changes. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L44a`. Read the prompt again with `cat ~/L44a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl get deploy -A
echo 'envoy-gateway-system envoy-gateway' > ~/controller
```{{copy}}

</details>

Terminal help: `startexam help L44a`

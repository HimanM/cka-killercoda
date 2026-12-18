## L16a · Two independent attachment checks

Repair 24   /   Route orders exists but does not attach to a shared Gateway. Its namespace is shop and the Gateway lives in edge.

Set allowedRoutes on edge/http to select gateway-access=allowed. Label the route namespace accordingly. Only explicitly allowed namespaces should attach. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L16a`. Read the prompt again with `cat ~/L16a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl label ns shop gateway-access=allowed
kubectl -n edge edit gateway edge
```{{copy}}

Under the http listener add

```yaml
allowedRoutes:
  namespaces:
    from: Selector
    selector:
      matchLabels:
        gateway-access: allowed
```{{copy}}

</details>

Terminal help: `startexam help L16a`

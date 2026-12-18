## L41a · Two different namespace permissions

Gateway 15   /   Allow attachment to listener http only from namespaces labeled gateway-access=allowed. The route is in apps.

Set allowedRoutes on edge/http to select gateway-access=allowed. Label the route namespace accordingly. Only explicitly allowed namespaces should attach. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L41a`. Read the prompt again with `cat ~/L41a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl label ns apps gateway-access=allowed
kubectl -n cka-gw edit gateway edge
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

Terminal help: `startexam help L41a`

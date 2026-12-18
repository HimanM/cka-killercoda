## L43b · Pending address or absent controller

Gateway 20   /   An existing class has no current acceptance. The authorized task says the controller Deployment was scaled to zero. Restore one replica.

Restore the original Envoy Gateway controller to one replica. Verify current-generation conditions and traffic on the new route. This lab reproduces a stalled controller by scaling it down. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L43b`. Read the prompt again with `cat ~/L43b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n envoy-gateway-system scale deploy envoy-gateway --replicas=1
kubectl -n envoy-gateway-system rollout status deploy/envoy-gateway
```{{copy}}

</details>

Terminal help: `startexam help L43b`

## L45b · Wrong identity and stale observations

Gateway 24   /   The route has generation 5 but its Accepted condition describes generation 3. It still says True.

Restore the original Envoy Gateway controller to one replica. Verify current-generation conditions and traffic on the new route. This lab reproduces a stalled controller by scaling it down. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L45b`. Read the prompt again with `cat ~/L45b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare observedGeneration with the current object generation and select the matching parent and controller. A previous success can outlive a failed edit. Retest the current rule through the intended listener.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Request flow`. For exact route fields, use the Gateway API reference and kubectl explain on the installed version.

**Worked solution**

```bash
kubectl -n envoy-gateway-system scale deploy envoy-gateway --replicas=1
kubectl -n envoy-gateway-system rollout status deploy/envoy-gateway
```{{copy}}

</details>

Terminal help: `startexam help L45b`

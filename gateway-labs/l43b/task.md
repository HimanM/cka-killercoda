## L43b · Pending address or absent controller

Gateway 20   /   An existing class has no current acceptance. The authorized task says the controller Deployment was scaled to zero. Restore one replica.

Restore the original Envoy Gateway controller to one replica. Verify current-generation conditions and traffic on the new route. This lab reproduces a stalled controller by scaling it down. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L43b`. Read the prompt again with `cat ~/L43b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Separate API discovery from controller ownership. Match controllerName to the running implementation, then inspect the class Accepted condition. A stored class alone cannot program a data plane.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `GatewayClass`. Check the installed version with kubectl explain.

[GatewayClass](https://gateway-api.sigs.k8s.io/reference/api-types/gatewayclass/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n envoy-gateway-system scale deploy envoy-gateway --replicas=1
kubectl -n envoy-gateway-system rollout status deploy/envoy-gateway
```{{copy}}

**Check controller ownership and observed generation**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
status:
  conditions:
    - type: Accepted
      status: "True"
      observedGeneration: 3
```

</details>

Terminal help: `startexam help L43b`

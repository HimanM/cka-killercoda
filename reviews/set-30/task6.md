## L43b · Pending address or absent controller

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 20   /   An existing class has no current acceptance. The authorized task says the controller Deployment was scaled to zero. Restore one replica.

**Question**

Give the kubectl operation and the minimal positive target replica count

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L43b.answer`

Select **Check** after solving. For details run `verifyexam L43b`. Read the prompt again with `cat ~/L43b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Separate API discovery from controller ownership. Match controllerName to the running implementation, then inspect the class Accepted condition. A stored class alone cannot program a data plane.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `GatewayClass`. Check the installed version with kubectl explain.

[GatewayClass](https://gateway-api.sigs.k8s.io/reference/api-types/gatewayclass/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L43b.answer`

```plain
scale 1
```{{copy}}

```bash
alias k=kubectl
k -n envoy-gateway-system get deploy
k -n envoy-gateway-system scale deploy/envoy-gateway --replicas=1
k -n envoy-gateway-system rollout status deploy/envoy-gateway
```{{copy}}

Check the actual owner before scaling. Verify the class condition, listener programming and parent status refresh in order. Repeat the request. If Helm or GitOps owns the replica count, reconcile the intended source too.

Forwarding to the application Service bypasses the proxy. It cannot test hostname routing or TLS termination at the Gateway.

</details>

Terminal help: `startexam help L43b`

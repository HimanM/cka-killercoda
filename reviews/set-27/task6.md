## L34b · Find the implementation and register its class

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 02   /   Envoy Gateway is already installed. Define cka-eg only if the lab needs a new class.

**Question**

Give the default Envoy Gateway controllerName for the new class

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L34b.answer`

Select **Check** after solving. For details run `verifyexam L34b`. Read the prompt again with `cat ~/L34b.txt`. Verify runtime behavior separately.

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

Save this line in `~/L34b.answer`

```plain
gateway.envoyproxy.io/gatewayclass-controller
```{{copy}}

```bash
alias k=kubectl
k get gatewayclass cka-eg
k apply --dry-run=server -f cka-eg.yaml
k apply -f cka-eg.yaml
k describe gatewayclass cka-eg
```{{copy}}

Use the class file in N17 after verifying the controller identity. Expect Accepted=True. If no current controller claims the class, inspect its deployment before creating a Gateway.

These drills use the cka-gw practice environment in G1. Reset to the G2 baseline between independent routing tasks.

</details>

Terminal help: `startexam help L34b`

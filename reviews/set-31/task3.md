## L45a · Wrong identity and stale observations

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 23   /   An unused class points to example.com/wrong. The task authorizes a new Envoy class. Keep existing traffic intact.

**Question**

Give the standard Envoy Gateway controllerName for the replacement

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L45a.answer`

Select **Check** after solving. For details run `verifyexam L45a`. Read the prompt again with `cat ~/L45a.txt`. Verify runtime behavior separately.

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

Save this line in `~/L45a.answer`

```plain
gateway.envoyproxy.io/gatewayclass-controller
```{{copy}}

```bash
alias k=kubectl
k get gatewayclass -o yaml
k apply -f cka-eg.yaml
k describe gatewayclass cka-eg
```{{copy}}

Use the verified controllerName in N17. This field is immutable on an existing class. Create the correct class under the assigned new name. For a different immutable gatewayClassName, provision a replacement Gateway and plan the route transition rather than patching ownership.

</details>

Terminal help: `startexam help L45a`

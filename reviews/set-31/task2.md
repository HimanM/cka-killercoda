## L44b · Find the controller outside kube-system

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 22   /   Gateway resources appear in discovery. Class status stays Pending and no proxy appears.

**Question**

Which GatewayClass spec field must match the running implementation?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L44b.answer`

Select **Check** after solving. For details run `verifyexam L44b`. Read the prompt again with `cat ~/L44b.txt`. Verify runtime behavior separately.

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

Save this line in `~/L44b.answer`

```plain
controllerName
```{{copy}}

```bash
alias k=kubectl
k api-resources --api-group=gateway.networking.k8s.io
k describe gatewayclass cka-eg
k -n envoy-gateway-system logs deploy/envoy-gateway --tail=40
```{{copy}}

Check that an implementation is installed and configured to watch this class. If present, compare controller identity and watch scope. Restore the specified implementation only when authorized. Wait for acceptance before diagnosing the proxy.

Installing definitions registers types. Installing and configuring a controller is a separate operation.

</details>

Terminal help: `startexam help L44b`

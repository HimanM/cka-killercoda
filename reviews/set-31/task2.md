## L44b · Find the controller outside kube-system

Gateway 22   /   Gateway resources appear in discovery. Class status stays Pending and no proxy appears.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Which GatewayClass spec field must match the running implementation?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L44b.answer`

Select **Check** after solving. For details run `verifyexam L44b`. Read the prompt again with `cat ~/L44b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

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

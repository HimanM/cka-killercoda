## L43a · Pending address or absent controller

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 19   /   An Envoy proxy Service exists with no external IP. Show a local request without installing a load balancer.

**Question**

Give the kubectl subcommand for a temporary local tunnel

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L43a.answer`

Select **Check** after solving. For details run `verifyexam L43a`. Read the prompt again with `cat ~/L43a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Locate the proxy Service belonging to the intended Gateway. Port-forward that Service and supply the expected Host header. A working local request proves the proxy path while external address provisioning remains separate.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Request flow`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L43a.answer`

```plain
port-forward
```{{copy}}

```bash
alias k=kubectl
k -n envoy-gateway-system get svc --show-labels
k -n envoy-gateway-system port-forward svc/PROXY 8888:80
```{{copy}}

Substitute the Service owned by edge in cka-gw. In another terminal run the G3 curl test with the host header. Success proves the tunneled proxy path. The external address is still unproven.

</details>

Terminal help: `startexam help L43a`

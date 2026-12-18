## L43a · Pending address or absent controller

Gateway 19   /   An Envoy proxy Service exists with no external IP. Show a local request without installing a load balancer.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the kubectl subcommand for a temporary local tunnel

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L43a.answer`

Select **Check** after solving. For details run `verifyexam L43a`. Read the prompt again with `cat ~/L43a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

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

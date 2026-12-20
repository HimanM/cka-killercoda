## L46b · Find the proxy that serves this Gateway

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 26   /   An old route still responds. A new route never gets status. Identify which workload to inspect.

**Question**

Which component reconciles new routes, controller or proxy?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L46b.answer`

Select **Check** after solving. For details run `verifyexam L46b`. Read the prompt again with `cat ~/L46b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare observedGeneration with the current object generation and select the matching parent and controller. A previous success can outlive a failed edit. Retest the current rule through the intended listener.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Request flow`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L46b.answer`

```plain
controller
```{{copy}}

```bash
alias k=kubectl
k -n cka-gw get httproute -o yaml
k -n envoy-gateway-system get deploy,pods
k -n envoy-gateway-system describe deploy envoy-gateway
```{{copy}}

The proxy can keep serving its last configuration. Repair the controller’s reported startup, image or access error. Wait for the new parent condition and a successful request to the new route. Repeat the old request to check for regression.

Inspect controller logs for reconciliation errors and proxy logs for individual requests. The two processes answer different questions.

</details>

Terminal help: `startexam help L46b`

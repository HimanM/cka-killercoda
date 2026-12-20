## L34a · Find the implementation and register its class

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 01   /   Identify the Gateway kinds and controllers available on the current cluster. Leave it unchanged.

**Question**

Which kubectl command word lists API resources and which kind records the controller name?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L34a.answer`

Select **Check** after solving. For details run `verifyexam L34a`. Read the prompt again with `cat ~/L34a.txt`. Verify runtime behavior separately.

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

Save this line in `~/L34a.answer`

```plain
api-resources GatewayClass
```{{copy}}

```bash
alias k=kubectl
k api-resources --api-group=gateway.networking.k8s.io
k get gatewayclass -o wide
k get deploy,ds,sts -A
```{{copy}}

Match each class’s spec.controllerName to the installed implementation. A CRD makes the kind discoverable. The class condition records whether a controller has accepted responsibility. Record both names.

</details>

Terminal help: `startexam help L34a`

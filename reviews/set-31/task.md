## L44a · Find the controller outside kube-system

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 21   /   There is no Gateway controller in kube-system. Locate it without modifying the cluster.

**Question**

Give the short kubectl flag for listing objects across all namespaces

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L44a.answer`

Select **Check** after solving. For details run `verifyexam L44a`. Read the prompt again with `cat ~/L44a.txt`. Verify runtime behavior separately.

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

Save this line in `~/L44a.answer`

```plain
-A
```{{copy}}

```bash
alias k=kubectl
k get gatewayclass -o yaml
k get deploy,ds,sts -A
k get pods -A -o wide
```{{copy}}

Read the controllerName and trace the matching implementation’s images and arguments. Record the namespace and workload. Separate a generated proxy Deployment from the reconciler. A managed control plane can run the controller externally.

</details>

Terminal help: `startexam help L44a`

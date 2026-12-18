## L44a · Find the controller outside kube-system

Gateway 21   /   There is no Gateway controller in kube-system. Locate it without modifying the cluster.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the short kubectl flag for listing objects across all namespaces

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L44a.answer`

Select **Check** after solving. For details run `verifyexam L44a`. Read the prompt again with `cat ~/L44a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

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

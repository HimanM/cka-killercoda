## L35a · Create the listener and attach the route

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 03   /   Create Gateway edge with exactly one HTTP listener, http on port 80 for app.example.com.

**Question**

Give listener name, protocol, port and hostname

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L35a.answer`

Select **Check** after solving. For details run `verifyexam L35a`. Read the prompt again with `cat ~/L35a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the class and listener before attaching a route. Match the parent name, namespace and sectionName. Confirm the Gateway is Programmed, then inspect the conditions for the intended route parent.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Gateway`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L35a.answer`

```plain
http HTTP 80 app.example.com
```{{copy}}

```bash
alias k=kubectl
k apply --dry-run=server -f edge-lab.yaml
k apply -f edge-lab.yaml
k -n cka-gw describe gateway edge
```{{copy}}

Use the first G2 document. Check gatewayClassName, listener name, hostname and protocol. Confirm listener conditions and the controller’s provisioning status. An address can remain pending on bare metal.

</details>

Terminal help: `startexam help L35a`

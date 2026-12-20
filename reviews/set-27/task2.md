## L32b · Name resolution and proxy bootstrap

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Network 20   /   A new kube-proxy-free cluster has no Service forwarding. Cilium tries the Kubernetes Service IP during startup.

**Question**

Which two Cilium Helm keys select a direct API endpoint, host first?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L32b.answer`

Select **Check** after solving. For details run `verifyexam L32b`. Read the prompt again with `cat ~/L32b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Identify the component implementing virtual IPs. A replacement agent can be healthy without kube-proxy, but it needs a direct API endpoint during bootstrap. Check its effective mode and a real Service request.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **virtual IPs service proxies**. Choose [Virtual IPs and Service Proxies](https://kubernetes.io/docs/reference/networking/virtual-ips/), then use Ctrl+F for `Proxy modes`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L32b.answer`

```plain
k8sServiceHost k8sServicePort
```{{copy}}

```bash
helm get values cilium -n kube-system
k -n kube-system get pods -o wide
nc -vz 192.0.2.10 6443
```{{copy}}

The agent must reach the API before it can program a virtual Service. Use a directly reachable, certificate-valid endpoint and port in k8sServiceHost and k8sServicePort. Check the rendered values and upgrade the intended release. Verify agent status and the API Service from a Pod.

A working TCP connection does not verify the server certificate. Keep name validation enabled.

</details>

Terminal help: `startexam help L32b`

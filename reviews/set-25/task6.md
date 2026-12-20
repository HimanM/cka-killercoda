## L28b · ClusterIP and NodePort fail separately

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Network 12   /   The same Service works in-cluster. External clients fail on a published NodePort.

**Question**

Give the Service spec field governing node-local external traffic

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L28b.answer`

Select **Check** after solving. For details run `verifyexam L28b`. Read the prompt again with `cat ~/L28b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the local endpoints on each addressed node with externalTrafficPolicy. Local can drop requests on a node without a backend. Verify the intended source-address behavior before changing policy.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **virtual IPs service proxies**. Choose [Virtual IPs and Service Proxies](https://kubernetes.io/docs/reference/networking/virtual-ips/), then use Ctrl+F for `Traffic policies`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L28b.answer`

```plain
externalTrafficPolicy
```{{copy}}

```bash
alias k=kubectl
k -n shop get svc web-public -o wide
k get nodes -o wide
curl -m 3 -i http://192.0.2.12:30080/
```{{copy}}

Read the allocated number and protocol. Confirm the chosen address is reachable and eligible under nodePortAddresses. For externalTrafficPolicy Local, try a node with a local ready backend. Check upstream and host filtering for that exact TCP port.

An iptables or eBPF path can forward packets without a user process listening on the NodePort. Do not rely on ss alone.

</details>

Terminal help: `startexam help L28b`

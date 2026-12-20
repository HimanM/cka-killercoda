## L5b · An outage across namespaces

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Clients cannot resolve kubernetes.default.svc.cluster.local. A direct connection to the API address succeeds. Use the observations below to plan your investigation.

**Question**

The configured nameserver has no usable backends. Which Deployment and namespace normally supply these endpoints on kubeadm?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L5b.answer`

Select **Check** after solving. For details run `verifyexam L5b`. Read the prompt again with `cat ~/L5b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the client’s nameserver and locate that exact Service. A Ready resolver with no selected addresses cannot receive normal queries. Compare an explicit resolver Pod query with the default path after repair.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debugging DNS resolution**. Choose [Debugging DNS Resolution](https://kubernetes.io/docs/tasks/administer-cluster/dns-debugging-resolution/), then use Ctrl+F for `EndpointSlices`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L5b.answer`

```plain
coredns kube-system
```{{copy}}

```bash
alias k=kubectl
k -n kube-system get pods -l k8s-app=kube-dns -o wide
k -n kube-system get endpointslice -l kubernetes.io/service-name=kube-dns
k -n kube-system logs deploy/coredns --previous --tail=40
```{{copy}}

If Pods are Pending, inspect placement and CNI events. For repeated exits, use the failing Pod’s previous logs. A loop message requires the upstream repair in J11. Verify ready addresses, an internal lookup and a known external lookup independently.

A Service object can survive a complete loss of the Pods behind it. Inspect the addresses.

</details>

Terminal help: `startexam help L5b`

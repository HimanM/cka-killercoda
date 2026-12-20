## L31a · No outside address and an HTTP error

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Network 13   /   A LoadBalancer Service has a working ClusterIP but the external address remains Pending.

**Question**

Which Service status path would contain a provisioned address? Start at status

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L31a.answer`

Select **Check** after solving. For details run `verifyexam L31a`. Read the prompt again with `cat ~/L31a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Start from where the caller runs. A pending external address can reflect absent load-balancer infrastructure while the Service already has endpoints. Test the supported path and report which address was actually reached.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **virtual IPs service proxies**. Choose [Service](https://kubernetes.io/docs/concepts/services-networking/service/), then use Ctrl+F for `LoadBalancer`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L31a.answer`

```plain
status.loadBalancer.ingress
```{{copy}}

```bash
alias k=kubectl
k -n shop describe svc public
k -n shop get svc public -o yaml
k get deploy,ds -A
```{{copy}}

Look for provider events, class selection, address pools, quotas and a compatible controller. In a bare lab without a provider, prove local connectivity via k -n shop port-forward svc/public 8080:80 and a second terminal. Record the missing external dependency.

</details>

Terminal help: `startexam help L31a`

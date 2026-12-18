## L31a · No outside address and an HTTP error

Network 13   /   A LoadBalancer Service has a working ClusterIP but the external address remains Pending.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Which Service status path would contain a provisioned address? Start at status

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L31a.answer`

Select **Check** after solving. For details run `verifyexam L31a`. Read the prompt again with `cat ~/L31a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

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

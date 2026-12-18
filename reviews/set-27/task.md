## L32a · Name resolution and proxy bootstrap

Network 14   /   CoreDNS restarts and its previous log reports a loop. Workloads fail internal and external lookups.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the previous-log flag and plugin detecting recursion

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L32a.answer`

Select **Check** after solving. For details run `verifyexam L32a`. Read the prompt again with `cat ~/L32a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/L32a.answer`

```plain
--previous loop
```{{copy}}

```bash
alias k=kubectl
k -n kube-system logs deploy/coredns --previous --tail=50
k -n kube-system get cm coredns -o yaml
sudo grep resolvConf /var/lib/kubelet/config.yaml
```{{copy}}

Follow forward targets to the actual upstream list. A local stub copied into a Pod can point back to itself. Select the verified non-looping resolver file in the managed kubelet configuration as in J11. Recreate affected DNS Pods safely and test both lookup types.

</details>

Terminal help: `startexam help L32a`

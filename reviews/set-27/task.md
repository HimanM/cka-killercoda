## L32a · Internal names stop resolving

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Clients cannot resolve kubernetes.default.svc.cluster.local. A direct connection to the API address succeeds. Use the observations below to plan your investigation.

**Question**

The last process exited after receiving its own forwarded query repeatedly. Give the logs flag for that instance and the plugin that diagnoses this condition.

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L32a.answer`

Select **Check** after solving. For details run `verifyexam L32a`. Read the prompt again with `cat ~/L32a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the previous container log before restarting. Trace the upstream resolver back to its destination. If forwarded queries return to the same listener, correct the upstream path and confirm stable restarts and fresh lookups.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **customizing DNS service**. Choose [Customizing DNS Service](https://kubernetes.io/docs/tasks/administer-cluster/dns-custom-nameservers/), then use Ctrl+F for `forward`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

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

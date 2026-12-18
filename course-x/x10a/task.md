## X10a · High availability under partial failure

A   Three control planes sit behind api.lab. Every third client request fails. Direct checks show cp2 failing readyz. Identify the failing dependency before taking another node down.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the failing host and the verbose readiness path to query directly

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X10a.answer`

Select **Check** after solving. For details run `verifyexam X10a`. Read the prompt again with `cat ~/X10a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Load-balancer backend count and etcd voter count can differ. Check the actual topology, especially with external etcd.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/X10a.answer`

```plain
cp2 /readyz?verbose
```{{copy}}

**Answer A   Test endpoints individually**

```bash
alias k=kubectl
k --server=https://cp1.lab:6443 --request-timeout=4s get --raw='/readyz?verbose'
k --server=https://cp2.lab:6443 --request-timeout=4s get --raw='/readyz?verbose'
k --server=https://cp3.lab:6443 --request-timeout=4s get --raw='/readyz?verbose'
```{{copy}}

This assumes those names appear on the respective serving certificates and are routable from the admin host. Otherwise use the valid local endpoint on each host. If cp2 fails, withdraw it from rotation through the assigned load-balancer procedure. Keep the healthy pair available. Repair cp2 and recheck readiness before readmitting it.

</details>

Terminal help: `startexam help X10a`

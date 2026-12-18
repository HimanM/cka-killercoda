## L24a · No network after bootstrap

Network 01   /   All nodes are NotReady after init. The runtime reports NetworkPluginNotReady. Decide whether to install a plugin.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Which standard directory should be checked for primary network configuration before installing another plugin?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L24a.answer`

Select **Check** after solving. For details run `verifyexam L24a`. Read the prompt again with `cat ~/L24a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/L24a.answer`

```plain
/etc/cni/net.d
```{{copy}}

```bash
alias k=kubectl
k get ds -A
k get nodes -o wide
sudo ls -la /etc/cni/net.d /opt/cni/bin
```{{copy}}

Check the intended networking design. If no primary plugin is installed, verify the Pod CIDR and deploy the supplied compatible add-on once. Watch the agent on every worker, node Ready and CoreDNS. Test a new non-host-network Pod.

</details>

Terminal help: `startexam help L24a`

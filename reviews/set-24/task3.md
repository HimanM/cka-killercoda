## L24a · No network after bootstrap

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Network 01   /   All nodes are NotReady after init. The runtime reports NetworkPluginNotReady. Decide whether to install a plugin.

**Question**

Which standard directory should be checked for primary network configuration before installing another plugin?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L24a.answer`

Select **Check** after solving. For details run `verifyexam L24a`. Read the prompt again with `cat ~/L24a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the selected CNI configuration, node agent and plugin binaries before making a change. Existing sandboxes may survive an agent outage. A new Pod obtaining an address and resolving a name is stronger evidence.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network plugins**. Choose [Network Plugins](https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/), then use Ctrl+F for `CNI`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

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

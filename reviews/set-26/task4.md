## L30b · Policy scope and leftover Flannel state

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Network 18   /   A planned migration removed the Flannel DaemonSet. New sandbox errors still mention flannel.

**Question**

Give the standard path containing old CNI config and the previous plugin name

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L30b.answer`

Select **Check** after solving. For details run `verifyexam L30b`. Read the prompt again with `cat ~/L30b.txt`. Verify runtime behavior separately.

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

Save this line in `~/L30b.answer`

```plain
/etc/cni/net.d flannel
```{{copy}}

```bash
sudo ls -la /etc/cni/net.d
sudo journalctl -u containerd -n 60 --no-pager
k get ds -A
```{{copy}}

Check which configuration the runtime loaded. Compare installation records and the replacement agent on that node. During an authorized drained migration, preserve then move aside only the confirmed obsolete file. Follow the vendor cutover procedure. Test newly attached Pods.

An old attachment can keep working after the installer disappears. Test a newly created Pod before declaring migration complete.

</details>

Terminal help: `startexam help L30b`

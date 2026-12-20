## L24b · No network after bootstrap

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Network 02   /   One worker fails CNI ADD with “failed to find plugin bridge”. Other workers are healthy.

**Question**

Give the missing plugin binary path in the standard CNI directory

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L24b.answer`

Select **Check** after solving. For details run `verifyexam L24b`. Read the prompt again with `cat ~/L24b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read FailedCreatePodSandBox for the exact plugin and operation. Compare the affected node’s configuration and allocation range with a working node. Preserve live allocations and test a fresh sandbox after repair.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network plugins**. Choose [Network Plugins](https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/), then use Ctrl+F for `CNI`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L24b.answer`

```plain
/opt/cni/bin/bridge
```{{copy}}

```bash
sudo journalctl -u containerd --since '10 min ago' --no-pager
sudo ls -l /opt/cni/bin/bridge
sudo ls -l /etc/cni/net.d
```{{copy}}

Read the selected configuration and runtime binary search path. Restore the matching plugin package or repair its installer on this node. Let the failed sandbox retry. Confirm a new IP and no further creation errors.

CNI configuration names a plugin type. The runtime must find a compatible executable with that name in the configured binary directories.

</details>

Terminal help: `startexam help L24b`

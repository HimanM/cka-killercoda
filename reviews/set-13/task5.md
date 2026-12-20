## J2 · A Pod has no IP address

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

After worker w2 was rebuilt, new Pods stay in ContainerCreating. Older Pods on w1 still serve requests. Events mention FailedCreatePodSandBox. Decide whether editing the Service can help.

**Question**

Which interface handles sandbox network setup, and which runtime handles it on a containerd worker?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J2.answer`

Select **Check** after solving. For details run `verifyexam J2`. Read the prompt again with `cat ~/J2.txt`. Verify runtime behavior separately.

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

Save this line in `~/J2.answer`

```plain
CNI containerd
```{{copy}}

**Case A   No network configuration**

```bash
alias k=kubectl
k -n shop describe pod api-0
k get pods -A -o wide --field-selector spec.nodeName=w2
k describe node w2
k get daemonsets -A
```{{copy}}

A bound Pod with a sandbox failure has passed scheduling. Read the entire runtime message. If the agent is missing on w2, compare its DaemonSet node selector, tolerations, init container logs and mounts with w1. A new label on w2 may have excluded it.

**Case B   A referenced executable is missing**

```bash
ssh w2
sudo crictl info
sudo journalctl -u kubelet -u containerd --since '10 min ago' | tail -80
sudo ls -la /etc/cni/net.d /opt/cni/bin
sudo grep -hE '"(type|cniVersion)"' /etc/cni/net.d/*.conf*
exit
```{{copy}}

These are common Linux paths. Read the actual CRI configuration if they differ. If a conflist requests portmap but the binary is missing, restore the matching plugin package or its installer on that host. If a CNI init container installs the files, repair its failed mount or image and watch it finish.

Event detail · Next check  

NetworkPluginNotReady · Check CRI status, the configured directories, the agent and its installer.  

Failed to assign an IP · Check the active address allocator and its pool. Continue at J4.  

Failed to pull sandbox image · Check the runtime image, node DNS, registry and trust. Pod DNS is unavailable at this stage.  

The runtime handles CNI calls. An empty directory is evidence only after you confirm which directory the runtime reads. Wait for a fresh sandbox attempt and prove the Pod acquired an IP before testing DNS.

</details>

Terminal help: `startexam help J2`

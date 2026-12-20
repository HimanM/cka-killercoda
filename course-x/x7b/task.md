## X7b · Prepare the right runtime socket

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

B   A new host also has containerd. kubeadm reports multiple CRI endpoints. The task explicitly requires containerd. Select it without uninstalling the other runtime.

**Question**

Give the kubeadm endpoint selection flag and the absolute containerd socket URI

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X7b.answer`

Select **Check** after solving. For details run `verifyexam X7b`. Read the prompt again with `cat ~/X7b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The crictl configuration affects that diagnostic client. It cannot change the kubelet’s selected runtime. Compare the actual kubelet arguments and instance configuration.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check which CRI socket responds before editing kubelet settings. A running engine alone is insufficient. Match the runtime and kubelet cgroup drivers and confirm a sandbox can start.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **container runtimes systemd**. Choose [Container Runtimes](https://kubernetes.io/docs/setup/production-environment/container-runtimes/), then use Ctrl+F for `cgroup`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X7b.answer`

```plain
--cri-socket unix:///run/containerd/containerd.sock
```{{copy}}

**Answer B   Name the socket in join configuration**

**fragment for a JoinConfiguration**

```yaml
nodeRegistration:
  criSocket: unix:///run/containerd/containerd.sock
```{{copy}}

```bash
sudo crictl --runtime-endpoint unix:///run/containerd/containerd.sock info
sudo kubeadm config validate --config /root/join.yaml
sudo kubeadm join --config /root/join.yaml --dry-run
```{{copy}}

Use the supplied complete join file including discovery. Review the dry run, then perform the authorized join without --dry-run. Check the registered containerRuntimeVersion and Ready status.

The crictl configuration affects that diagnostic client. It cannot change the kubelet’s selected runtime. Compare the actual kubelet arguments and instance configuration.

</details>

Terminal help: `startexam help X7b`

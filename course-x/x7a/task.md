## X7a · Prepare the right runtime socket

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A   A Debian worker has Docker Engine and a supplied cri-dockerd package. Docker works. The CRI probe fails. Enable the intended adapter and prove that kubelet can use its socket.

**Question**

Give the cri-dockerd socket unit name and the crictl command word to check runtime status

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X7a.answer`

Select **Check** after solving. For details run `verifyexam X7a`. Read the prompt again with `cat ~/X7a.txt`. Verify runtime behavior separately.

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

Save this line in `~/X7a.answer`

```plain
cri-docker.socket info
```{{copy}}

**Answer A   Check both units**

```bash
sudo systemctl status docker cri-docker.socket cri-docker.service
sudo systemctl cat cri-docker.socket
sudo systemctl enable --now cri-docker.socket
sudo ss -xl | grep cri-dockerd
sudo crictl --runtime-endpoint unix:///run/cri-dockerd.sock info
sudo systemctl status cri-docker.service --no-pager
```{{copy}}

Read ListenStream before choosing the endpoint. A socket-activated service may start on the first request. Check the runtime condition and separately inspect NetworkReady. Persist the expected endpoint through the assigned kubeadm or kubelet configuration.

**Compare the kubelet runtime socket and cgroup driver**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
kind: KubeletConfiguration
apiVersion: kubelet.config.k8s.io/v1beta1
containerRuntimeEndpoint: unix:///run/containerd/containerd.sock
cgroupDriver: systemd
```

</details>

Terminal help: `startexam help X7a`

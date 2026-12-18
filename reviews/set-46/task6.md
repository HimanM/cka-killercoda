## X7a · Prepare the right runtime socket

A   A Debian worker has Docker Engine and a supplied cri-dockerd package. Docker works. The CRI probe fails. Enable the intended adapter and prove that kubelet can use its socket.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the cri-dockerd socket unit name and the crictl command word to check runtime status

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X7a.answer`

Select **Check** after solving. For details run `verifyexam X7a`. Read the prompt again with `cat ~/X7a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The crictl configuration affects that diagnostic client. It cannot change the kubelet’s selected runtime. Compare the actual kubelet arguments and instance configuration.

</details>

<details><summary>Solution and commands</summary>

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

</details>

Terminal help: `startexam help X7a`

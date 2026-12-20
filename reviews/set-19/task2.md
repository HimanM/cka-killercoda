## L7b · Read the host before changing the node

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 33   /   Kubelet logs a CRI connection failure. crictl without a specified endpoint also fails.

**Question**

Give the crictl flag for choosing a socket and command for reporting runtime information

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L7b.answer`

Select **Check** after solving. For details run `verifyexam L7b`. Read the prompt again with `cat ~/L7b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the kubelet journal for the socket it actually dials. Test the runtime at that path. A healthy daemon on another socket cannot start this kubelet’s Pods.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **container runtimes systemd**. Choose [Container Runtimes](https://kubernetes.io/docs/setup/production-environment/container-runtimes/), then use Ctrl+F for `containerd`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L7b.answer`

```plain
--runtime-endpoint info
```{{copy}}

```bash
sudo systemctl cat kubelet
sudo cat /var/lib/kubelet/instance-config.yaml
sudo crictl --runtime-endpoint unix:///run/containerd/containerd.sock info
```{{copy}}

Locate the actual socket in the startup flags and runtime service. If a Docker adapter is required, verify its unit and socket separately. Correct the active kubelet setting, restart the affected service and repeat crictl against the intended endpoint. Check creation of a new sandbox.

A stale crictl default can disagree with the kubelet. Match the tested socket to the process.

</details>

Terminal help: `startexam help L7b`

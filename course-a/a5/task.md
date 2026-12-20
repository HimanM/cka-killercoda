## A5 · Prepare Linux and the runtime

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Prepare a fresh Debian lab node for a supplied containerd installation. The lab CNI requires IPv4 forwarding and the kubelet uses systemd cgroups. Verify the CRI before joining.

**Question**

IPv4 forwarding sysctl and containerd cgroup option for systemd

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A5.answer`

Select **Check** after solving. For details run `verifyexam A5`. Read the prompt again with `cat ~/A5.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Docker Engine alone does not expose CRI. A lab that specifies cri-dockerd needs its adapter socket and service. Match the endpoint in kubeadm, kubelet and crictl.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check which CRI socket responds before editing kubelet settings. A running engine alone is insufficient. Match the runtime and kubelet cgroup drivers and confirm a sandbox can start.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **container runtimes systemd**. Choose [Container Runtimes](https://kubernetes.io/docs/setup/production-environment/container-runtimes/), then use Ctrl+F for `cgroup`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A5.answer`

```plain
net.ipv4.ip_forward SystemdCgroup
```{{copy}}

**Inspect first**

```bash
sudo -i
uname -r
ip -br address
ip route
swapon --show
stat -fc %T /sys/fs/cgroup
containerd --version
systemctl status containerd --no-pager
grep -nE 'disabled_plugins|SystemdCgroup' /etc/containerd/config.toml
```{{copy}}

Choose a non-overlapping Pod CIDR, Service CIDR and host network. Confirm the hostname and machine identifiers are unique. Apply the lab swap policy and the kernel modules required by the chosen CNI. A blanket swap change can exhaust memory on a busy host.

**Configure the required forwarding**

```bash
printf 'net.ipv4.ip_forward = 1\n' > /etc/sysctl.d/90-k8s-lab.conf
sysctl -p /etc/sysctl.d/90-k8s-lab.conf
systemctl enable --now containerd
crictl --runtime-endpoint unix:///run/containerd/containerd.sock info
kubeadm config images list
```{{copy}}

If CRI is disabled, back up the runtime configuration. Enable the CRI plugin and set SystemdCgroup = true in the installed version’s runc options when required. The table path differs between containerd 1.x and 2.x. Restart the runtime after an actual edit and repeat the CRI test.

Signal · Meaning  

RuntimeReady true · Kubelet can use the CRI service to manage containers.  

NetworkReady false · On a new node the CNI may still be absent. Recheck after networking is installed.  

Docker Engine alone does not expose CRI. A lab that specifies cri-dockerd needs its adapter socket and service. Match the endpoint in kubeadm, kubelet and crictl.

**Compare the kubelet runtime socket and cgroup driver**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
kind: KubeletConfiguration
apiVersion: kubelet.config.k8s.io/v1beta1
containerRuntimeEndpoint: unix:///run/containerd/containerd.sock
cgroupDriver: systemd
```

</details>

Terminal help: `startexam help A5`

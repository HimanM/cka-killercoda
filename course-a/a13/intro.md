## A13 · Back up the host and its trust chain

**Written checkpoint.** No resources are provisioned.

### A single kubeadm lab has a current etcd snapshot. Its host disk is failing. Preserve the local files needed to use the snapshot on a replacement host. The node uses containerd and stacked etcd.

### Question

Default kubeadm directory containing local signing keys and certificates

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A13.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

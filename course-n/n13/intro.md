## N13 · Render a CNI before installing it

**Written checkpoint.** No resources are provisioned.

### A new kubeadm cluster keeps kube-proxy. Render Cilium chart 1.20.6 using cluster-pool IPAM with IPv4 pool 10.244.0.0/16 and per-node /24 blocks. Confirm the effective values before installing.

### Question

Give the kubeProxyReplacement value and the per-node numeric IPv4 prefix length

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N13.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

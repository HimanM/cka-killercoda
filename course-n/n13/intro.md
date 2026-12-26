**Written checkpoint.** No cluster resources are provisioned.

A new `kubeadm` cluster keeps `kube-proxy`. When configuring Cilium chart `1.20.6` with `cluster-pool` IPAM, IPv4 pool `10.244.0.0/16`, and per-node `/24` blocks, identify the required `kubeProxyReplacement` value and numeric per-node IPv4 prefix length.

### Question

Give the kubeProxyReplacement value and the per-node numeric IPv4 prefix length

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/N13.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

## A10 · Where kubeadm configuration comes from

**Written checkpoint.** No resources are provisioned.

### An instruction says to use --config "$CFG", but there is no such file in the backup. The API is still available. Recover the cluster-wide settings and identify which node-specific values are missing.

### Question

Namespace, ConfigMap name and data key for kubeadm cluster settings

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A10.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

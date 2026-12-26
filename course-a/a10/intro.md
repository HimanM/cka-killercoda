**Written checkpoint.** No cluster resources are provisioned.

An upgrade or recovery step references `--config` with variable `$CFG`, but no configuration file exists in the local backup while the API server is still reachable. Recover the cluster-wide kubeadm configuration and identify which node-specific settings are absent.

### Question

Namespace, ConfigMap name and data key for kubeadm cluster settings

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/A10.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

**Written checkpoint.** No cluster resources are provisioned.

After control-plane recovery, the API server is ready, but a joining worker receives `Forbidden` when reading ConfigMap `cluster-info` in namespace `kube-public`. Using standard kubeadm token discovery, identify the missing bootstrap resource without resetting the worker.

### Question

Namespace and ConfigMap required for public bootstrap discovery

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/A15.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

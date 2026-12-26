**X7b · Prepare the right runtime socket**

**Written checkpoint.** No cluster resources are provisioned.

A new host also has `containerd`, and kubeadm reports multiple CRI endpoints. Select `containerd` explicitly without uninstalling the other runtime.

### Question

Give the kubeadm endpoint selection flag and the absolute containerd socket URI

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/X7b.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

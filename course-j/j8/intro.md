## J8 · No kube-proxy DaemonSet

**Written checkpoint.** No resources are provisioned.

### The cluster has no kube-proxy Pods. Services work on w1. A client on w2 cannot reach a ClusterIP even though the target is healthy. Check whether Cilium intentionally handles forwarding.

### Question

With Cilium proxy replacement, which DaemonSet should you inspect instead?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J8.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

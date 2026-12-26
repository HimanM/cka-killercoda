**Written checkpoint.** No cluster resources are provisioned.

All `Ready` backend Pods respond directly by Pod IP, but one node fails to forward traffic to the Service `ClusterIP`.
- Identify the active forwarding mechanism before inspecting packet-forwarding rules on the affected node.

### Question

Which kube-system DaemonSet should be checked first in standard kubeadm, then which common eBPF replacement?

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/J27.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

**A20 · Resume bootstrap through the first API response**

**Written checkpoint.** No cluster resources are provisioned.

A single-control-plane kubeadm initialization stopped partway through. You have a validated `/root/recovery.yaml` and a protected host backup; identify the next kubeadm phase to wait for control-plane readiness.

### Question

After kubeadm init phase, name the phase that waits for the control plane

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/A20.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

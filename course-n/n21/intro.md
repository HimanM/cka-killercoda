## N21 · Cilium before the first Service works

**Written checkpoint.** No resources are provisioned.

### Build a new lab explicitly designed to replace kube-proxy. The API advertises 10.0.0.11:6443 and a verified Cilium chart is available. Preserve a different, healthy proxy-based cluster unchanged.

### Question

Cilium Helm settings for the direct API host and port, key=value form, host first

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N21.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

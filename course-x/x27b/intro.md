## X27b · Mount a block device or recover a claim

**Written checkpoint.** No resources are provisioned.

### B   A retained 5Gi PV named db-old cannot bind to a replacement claim. The new PVC requests 8Gi. The former claim is gone. The application only requires 5Gi.

### Question

Give the maximum compatible request and reclaim policy that protects this volume

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X27b.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

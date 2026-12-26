**P9 · Install cert-manager from a pinned chart**

**Written checkpoint.** No cluster resources are provisioned.

Install `cert-manager` version `v1.22.0` into namespace `cert-manager` with its CRDs enabled. Render the chart first to determine which Helm values override enables CRD installation.

### Question

Give the cert-manager values override to enable CRD installation

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/P9.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

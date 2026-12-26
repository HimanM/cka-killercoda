**S4 · Expand a claim and diagnose Pending**

**Written checkpoint.** No cluster resources are provisioned.

Expand PersistentVolumeClaim `orders` in namespace `shop` from `5Gi` to `8Gi` without replacing it, while a second claim stays `Pending`. Identify the target capacity and the binding mode that requires a scheduled consumer Pod.

### Question

Target capacity and binding mode requiring a scheduled consumer

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/S4.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

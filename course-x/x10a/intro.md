**Written checkpoint.** No cluster resources are provisioned.

Three control-plane nodes sit behind `api.lab`, and every third client request fails. Direct checks show `cp2` failing `readyz`. Identify the failing host and readiness path to query directly before taking another node down.

### Question

Give the failing host and the verbose readiness path to query directly

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/X10a.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

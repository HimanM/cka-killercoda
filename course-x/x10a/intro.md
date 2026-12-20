## X10a · High availability under partial failure

**Written checkpoint.** No resources are provisioned.

### A   Three control planes sit behind api.lab. Every third client request fails. Direct checks show cp2 failing readyz. Identify the failing dependency before taking another node down.

### Question

Give the failing host and the verbose readiness path to query directly

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X10a.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

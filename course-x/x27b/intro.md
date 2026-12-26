**Written checkpoint.** No cluster resources are provisioned.

A `Released` `5Gi` PersistentVolume named `db-old` cannot bind to a replacement PersistentVolumeClaim that requests `8Gi`. The former claim is gone and the application only requires `5Gi`.

### Question

Give the maximum compatible request and reclaim policy that protects this volume

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/X27b.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

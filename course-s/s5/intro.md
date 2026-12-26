**Written checkpoint.** No cluster resources are provisioned.

Create a `10Gi` local PersistentVolume backed by a disk already mounted at `/mnt/archive` on a specific worker node, preserving data after claim deletion without creating a dynamic StorageClass. Identify the local path, the mandatory node-affinity field under `spec`, and the reclaim policy.

### Question

Local PV path, mandatory topology field under spec and required reclaim policy

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/S5.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

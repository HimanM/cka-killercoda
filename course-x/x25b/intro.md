**Written checkpoint.** No cluster resources are provisioned.

A new static PersistentVolumeClaim must avoid all dynamic provisioning even though the cluster has a default StorageClass. Specify the `storageClassName` value to set on the PVC.

### Question

Give the storageClassName value as a double-quoted empty string

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/X25b.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

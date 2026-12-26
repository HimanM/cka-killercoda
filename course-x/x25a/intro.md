**Written checkpoint.** No cluster resources are provisioned.

PersistentVolumeClaim `scratch` in namespace `dev` uses a StorageClass with `WaitForFirstConsumer` and remains `Pending` with no Pods using it. Create a consuming Pod without bypassing the scheduler.

### Question

Which exact Pod spec field bypasses scheduling and must be avoided?

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/X25a.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

**Written checkpoint.** No cluster resources are provisioned.

The `1Gi` PersistentVolumeClaim `chair` in namespace `seat` stays `Pending` while local PersistentVolume `rack-two` on host `two` remains `Available` under a delayed-binding StorageClass. Identify the binding mode and the eligible hostname for a consumer Pod.

### Question

The volume is on host two. Give its binding mode and eligible hostname

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/S9.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

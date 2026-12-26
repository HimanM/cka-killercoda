**X26a · One node, one Pod and one retained disk**

**Written checkpoint.** No cluster resources are provisioned.

Two Pods on the same worker node mount a `ReadWriteOnce` PersistentVolumeClaim, while the task requires a single writer Pod cluster-wide. Explain the observation and choose a suitable access mode for a new claim.

### Question

Current and desired Kubernetes access modes, in full

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/X26a.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

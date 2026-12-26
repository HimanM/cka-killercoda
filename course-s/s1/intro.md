**Written checkpoint.** No cluster resources are provisioned.

A cluster provides CSI driver `disk.lab.example`. Define StorageClass `fast` with `WaitForFirstConsumer` binding, volume expansion enabled, and reclaim policy `Retain`, making it the only default StorageClass while existing class `slow` is currently the default.

### Question

Binding mode, expansion boolean and reclaim policy for fast

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/S1.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

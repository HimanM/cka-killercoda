**Written checkpoint.** No cluster resources are provisioned.

An `Available` PersistentVolume named `archive` has capacity `10Gi`, access mode `ReadWriteOnce`, volumeMode `Filesystem`, and no `storageClassName`. Bind it to PersistentVolumeClaim `history` in namespace `shop` without provisioning a new disk, and mount it at `/history` in a reader Pod.

### Question

Which PVC spec key explicitly selects the PV and what is its value here?

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/S2.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

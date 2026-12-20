## S2 · Bind an existing volume and mount it

**Written checkpoint.** No resources are provisioned.

### An Available PV named archive has 10Gi, ReadWriteOnce, Filesystem and no storage class. Bind it to shop/history without provisioning a new disk. Mount it at /history in a reader Pod.

### Question

Which PVC spec key explicitly selects the PV and what is its value here?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/S2.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

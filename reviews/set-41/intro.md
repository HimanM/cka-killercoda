**T14 · Understand a NOSPACE alarm**

**Written checkpoint.** No cluster resources are provisioned.

The API server reads existing objects normally, but new writes intermittently fail with `database space exceeded` in the API server logs while host filesystem free space is ample.
- Distinguish between a full `etcd` backend quota and a full host filesystem.

### Question

etcd alarm name for quota exhaustion, then the maintenance operation that returns unused space to the filesystem

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/T14.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

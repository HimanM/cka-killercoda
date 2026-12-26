In namespace `placement`, deploy a second scheduler using `~/deployment.yaml` and `~/scheduler.yaml`:
- Configure `KubeSchedulerConfiguration` with profile `audit-scheduler` and leader election on Lease `audit-lock` in namespace `placement`, stored in ConfigMap `audit-scheduler` under key `config.yaml`.
- Keep the existing `invoice` Pod in namespace `placement` scheduled by `audit-scheduler` without modifying the default scheduler or the prepared `ServiceAccount` and RBAC.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

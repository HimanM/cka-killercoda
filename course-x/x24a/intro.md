Place Deployment `search` in namespace `shop` only on nodes labeled `disk=ssd`. Prefer spreading replicas across different hostnames while keeping all replicas schedulable when only one SSD node remains.

Use `nodeSelector` and preferred `kubernetes.io/hostname` pod anti-affinity for `app=search` in namespace `shop`. Real SSD labels are optional.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

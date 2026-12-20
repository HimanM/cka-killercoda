## X24a · Place replicas without violating admission

### A   Place shop/search on disk=ssd nodes only. Prefer different hosts for its replicas. Keep all replicas schedulable when only one SSD node remains.

Use nodeSelector and preferred hostname anti-affinity for app=search. Real SSD labels are optional.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

## L11a · Access denied and kubelet identity

### Repair 17   /   The audit account can get Pods but receives Forbidden for logs in shop.

In shop repair the audit Role. Permit get on pods/log while retaining Pod read and denying Secret read. Keep the existing binding.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

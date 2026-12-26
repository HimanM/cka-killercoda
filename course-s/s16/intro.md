Bound PersistentVolumeClaim `data` in namespace `vault` is pinned to the tainted control-plane node.
- Recreate `Pending` Pod `reader` in namespace `vault` with the required toleration while keeping container `app`, its command, and the node taint and disk.
- Add container `audit` using `busybox:1.36` with command `["sleep", "3600"]`.
- Mount volume `files` at `/data` in both containers: writable for `app` and read-only for `audit`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

#### The bound claim vault/data is local to the tainted control plane. Recreate Pending Pod vault/reader there with the required toleration. Keep app and its command. Add audit using busybox:1.36 and sleep 3600. Mount files at /data in both containers, writable for app and read-only for audit. Keep the node taint and disk.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

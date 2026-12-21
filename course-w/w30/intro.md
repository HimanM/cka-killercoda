#### Repair standalone Pod studio/tail. Container app must use busybox:1.36, start a shell and run tail -f /config/log.txt as its argument. Keep the read-only feed mount at /config from ConfigMap journal. Recreate only the Pod.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

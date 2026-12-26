A writer Pod has finished and been removed. Preserve PersistentVolumeClaim `exports` in namespace `vault` and its bound PersistentVolume.
- Create Pod `reader` in namespace `vault` with container `app` (`busybox:1.36`), mounting claim `exports` as volume `files` at `/data` (`readOnly: true`).
- Keep Pod `reader` running and save the unchanged `/data/receipt` line in `~/receipt.txt`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

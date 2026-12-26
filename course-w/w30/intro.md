Repair standalone Pod `tail` in namespace `studio`:
- Recreate Pod `tail` with container `app` using image `busybox:1.36`, shell command `/bin/sh` `-c`, and argument `tail -f /config/log.txt`.
- Keep volume `feed` from `ConfigMap` `journal` mounted read-only at `/config`.
- Recreate only Pod `tail`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

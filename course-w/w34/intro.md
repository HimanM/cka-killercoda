Recreate standalone Pod `banner` in namespace `studio`:
- Set environment variable `REGION` to `east` on container `app` so it prints `east` at startup.
- Keep image `busybox:1.36`, the existing shell command, and the `track` label.
- Ensure Pod `banner` stays `Running` and Ready.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

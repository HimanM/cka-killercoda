Deployment `queue-worker` in namespace `worker-lab` keeps restarting in `CrashLoopBackOff`.

- Diagnose why the container exits and fix the configuration so both replicas run `Ready`.
- Do not change the container command or image (`busybox:1.36`).

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

In namespace `shop`, Deployment `worker` is failing after its memory limit was lowered. Diagnose the termination event, update Deployment `worker` to a `64Mi` memory limit while keeping its command, image, and `4Mi` memory request unchanged, and verify a healthy replacement Pod.

Do not modify the container command or memory request on Deployment `worker` in namespace `shop`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

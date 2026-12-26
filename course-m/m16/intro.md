Save the previous logs of container `app` in Pod `checkout` in namespace `shop` to `/tmp/previous.log`. Identify the last termination reason, then find the Pod using the most CPU in namespace `shop`.

Wait for Pod `checkout` to restart before inspecting the previous log; its missing file is intentional. Report the termination reason and top CPU Pod separately if metrics are missing.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

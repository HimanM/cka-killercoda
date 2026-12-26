Create a `NodePort` Service named `web-public` in namespace `shop`:
- Select Pods with label `app=web`.
- Expose Service port `80` targeting container port `80` with `nodePort` `30081`.
- Preserve the existing Service `web`.

Keep Service `web` in namespace `shop` unchanged.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

## N3 · Expose an app on a fixed NodePort

### Expose app=web Pods in shop on Service port 80 and node port 30081. The containers listen on 80. Preserve the existing internal Service by creating a separate one.

Create web-public. Keep web intact.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

- Connect to worker node `node01` and locate kubelet's configured `staticPodPath` without changing the kubelet configuration.
- Place a static Pod manifest in that directory for Pod `node-agent` in namespace `edge-node` running image `busybox:1.36` with a `sleep 3600` command.
- Verify that mirror Pod `node-agent-node01` in namespace `edge-node` is `Ready` on `node01`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

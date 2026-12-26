DaemonSet `agent` in namespace `ops` uses `hostNetwork`. Ordinary Pods resolve `api.shop`, but this agent uses node DNS. Preserve host networking and enable cluster lookup.

Update the DaemonSet `agent` Pod template in namespace `ops`. Its selector intentionally has no matching nodes.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

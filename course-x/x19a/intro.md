## X19a · A resolver works only for some clients

### A   An agent DaemonSet uses hostNetwork. Ordinary Pods resolve api.shop but this agent uses node DNS. Preserve host networking and enable cluster lookup.

Namespace ops. Update the agent DaemonSet template. Its selector intentionally has no matching nodes.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

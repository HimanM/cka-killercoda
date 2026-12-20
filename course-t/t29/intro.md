## T29 · Transfer leadership without losing quorum

### A separate three-voter store runs on 127.0.0.1 at ports 16379, 16389 and 16399. Transfer leadership to a different healthy voter. Preserve all members and marker=before. Commit handoff=done after the transfer. Never use the kubeadm store on 2379.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

A separate `3`-voter `etcd` store listens on `127.0.0.1` at ports `16379`, `16389`, and `16399`:
- Transfer leadership to a different healthy voting member.
- Preserve all existing members and keep `marker=before`.
- Commit `handoff=done` after the transfer.

Do not use or modify the `kubeadm` `etcd` store on port `2379`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

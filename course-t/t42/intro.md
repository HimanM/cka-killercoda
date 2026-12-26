Worker node `node01` is `NotReady` after a host configuration change, and Pod `waiting` in namespace `cka-proof` cannot start.

- Connect to `node01` over SSH, diagnose the host service, and restore `kubelet`.
- Verify `node01` returns to `Ready` and Pod `waiting` runs `Ready` on `node01`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

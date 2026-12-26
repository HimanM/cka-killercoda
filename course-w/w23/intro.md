In namespace `studio`, complete the staged rollout of StatefulSet `ledger`:
- Ensure both ordinals (`ledger-0` and `ledger-1`) run with `TRACK=blue`.
- Keep `2` replicas, preserve StatefulSet `ledger`, and enable automatic `RollingUpdate` for all ordinals.
- Do not delete Pods manually.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

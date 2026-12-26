Pod `job` in namespace `shop` has two scheduling gates: `queue.example/approved` and `queue.example/security`. Remove only `queue.example/approved` while preserving `queue.example/security` and the original Pod UID.

Keep `queue.example/security` in place so Pod `job` in namespace `shop` deliberately stays unscheduled.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

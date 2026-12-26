In namespace `studio`, both replicas (`ledger-0` and `ledger-1`) of StatefulSet `ledger` must be resolvable from Pod `client` by their individual DNS names under `peers.studio.svc.cluster.local`. Restore both DNS lookups without replacing StatefulSet `ledger`, Service `peers`, or Pod `ledger-0`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

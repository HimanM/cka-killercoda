Helm release `cd` in namespace `shop` was installed from `~/chart` with an unrecognized values key, leaving `1` server replica. Upgrade release `cd` using the chart's recognized key so `3` replicas of Deployment `server` are `Ready`.

Inspect `~/chart/values.yaml` and `~/chart/templates` for the recognized replica key and verify the Helm release state.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

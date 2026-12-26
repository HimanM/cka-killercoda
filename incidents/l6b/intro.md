Inspect the node diagnostics in `~/events.txt` and repair the `nodeSelector` in `~/calico-node.yaml` so DaemonSet `calico-node` covers the affected Linux worker while preserving `kubernetes.io/os` selection.

Validate `~/calico-node.yaml` locally only; do not install Calico onto this cluster.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

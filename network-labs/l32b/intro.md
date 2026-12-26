Inspect `~/bootstrap.txt` and update `~/values.yaml` so Cilium uses direct API access instead of the Service VIP while keeping `kube-proxy` replacement enabled. Use unquoted keys and values.

Edit `~/values.yaml` locally only and do not replace the cluster CNI.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

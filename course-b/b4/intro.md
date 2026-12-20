## B4 · Repair the API with kubectl offline

### The API process exits after a manifest edit. Recover access in the isolated exam cluster. Preserve the original etcd data and PKI. A copy of the correct manifest is available inside the training node.

Restore API readiness on exam-control-plane. Inspect the static Pod and etcd listener. Keep the same data and original cluster identity. A known-good copy is in /root/api.original on the node. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

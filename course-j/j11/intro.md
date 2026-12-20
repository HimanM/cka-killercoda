## J11 · Applications cannot resolve names

### From drill/probe, restore access by name to kubernetes.default.svc.cluster.local. Keep the original client and Service. Investigate before making changes.

Restore the original lookup path without replacing the cluster. Verify a fresh lookup from the affected client. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

## B3 · Clients lose access by name

### From drill/probe, restore access by name to kubernetes.default.svc.cluster.local. Keep the original client and Service. Investigate the failure before editing. Work only on the dedicated kind cluster.

Restore the original lookup path. Verify the result from drill/probe. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

## J28 · A small response works, a large one stalls

### A Flannel VXLAN cluster has a 1500-byte IPv4 underlay. A remote HTTP health check succeeds. A large response from the same server hangs. The same transfer works locally. Test the path before blaming DNS or changing the application.

Adapted lab. Repair the interface MTU inside exam-worker. Use the underlay MTU minus 50 bytes for IPv4 VXLAN. Verify the corrected flannel.1 setting. This lab grades the interface, not an external WAN. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

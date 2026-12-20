## J7 · One node lost Service forwarding

### From w2, every ready backend works by Pod IP but the numeric ClusterIP times out. The same Service works from w1. Both clients have the same labels. Find the proxy responsible for the failing path.

Restore kube-proxy placement. Prove drill/probe can reach the new Service site on port 80. Leave the application intact. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

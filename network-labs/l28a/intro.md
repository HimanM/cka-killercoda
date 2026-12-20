## L28a · ClusterIP and NodePort fail separately

### Network 08   /   Every backend accepts direct requests. The Service IP fails from clients on w2 only.

Restore kube-proxy placement. Prove drill/probe can reach the new Service site on port 80. Leave the application intact. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

## L31a · No outside address and an HTTP error

### Network 13   /   A LoadBalancer Service has a working ClusterIP but the external address remains Pending.

Adapted lab. The kind environment has no cloud load balancer. Preserve the existing LoadBalancer and demonstrate a working fallback by saving the NodePort response to ~/response. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

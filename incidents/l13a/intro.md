## L13a · Missing agents and stalled initialization

### Repair 19   /   A DaemonSet has a lower desired count than expected. One labeled worker has no agent.

Two nodes have pool=monitor. Make the agent DaemonSet cover both without changing either node. Retain its selector. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

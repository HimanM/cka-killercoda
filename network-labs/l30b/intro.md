## L30b · Policy scope and leftover Flannel state

### Network 18   /   A planned migration removed the Flannel DaemonSet. New sandbox errors still mention flannel.

Restore the missing Flannel agent with ~/fault/flannel.yaml. Create another BusyBox Pod named fresh in drill and verify DNS from it. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

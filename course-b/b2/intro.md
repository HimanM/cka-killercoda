## B2 · Recover a removed Flannel agent

### A maintenance action removed the node networking DaemonSet after a successful baseline. Existing traffic may still work. Recover the missing component from the supplied manifest without rebuilding the cluster.

Restore the missing Flannel agent with ~/fault/flannel.yaml. Create another BusyBox Pod named fresh in drill and verify DNS from it. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

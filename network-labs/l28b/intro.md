## L28b · ClusterIP and NodePort fail separately

### Network 12   /   The same Service works in-cluster. External clients fail on a published NodePort.

In drill, make the original NodePort 30080 serve through either node. Keep one backend on the worker. Test the control-plane node address from the Ubuntu host. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

## L24b · No network after bootstrap

### Network 02   /   One worker fails CNI ADD with “failed to find plugin bridge”. Other workers are healthy.

Recover CNI ADD on exam-worker. A misplaced plugin is under /root on that node. Recover drill/waiting without deleting the cluster. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

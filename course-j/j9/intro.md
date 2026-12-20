## J9 · NodePort works on one address only

### The external tester reaches w1:30080 but fails on w2. From w1, localhost:30080 also fails. Determine which result matters and how to repair the affected external path.

In drill, make the original NodePort 30080 serve through either node. Keep one backend on the worker. Test the control-plane node address from the Ubuntu host. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

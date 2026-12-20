## L26b · A broken tunnel or an overlapping subnet

### Network 19   /   Connecting a VPN diverts a Pod subnet. Traffic to that subnet fails, while another remote subnet works.

Inside exam-control-plane repair the accidental route to the worker backend Pod. Leave Flannel and both original Pods intact. Test from drill/local to the worker Pod IP on 80. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

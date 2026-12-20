## L25a · IP pools and remote Pod paths

### Network 03   /   Agents are Ready. One worker cannot allocate any more addresses, although its Node object still lists a Pod CIDR.

On exam-worker the host-local allocation range is artificially restricted. Repair /etc/cni/net.d/10-flannel.conflist using the original under /root and get drill/waiting online. Never clear existing leases. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

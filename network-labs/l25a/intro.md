Pod `waiting` in namespace `drill` cannot allocate an IP address on `exam-worker` even though the node lists a `podCIDR`. On `exam-worker`, repair `/etc/cni/net.d/10-flannel.conflist` using the original file under `/root` without clearing existing leases, and bring Pod `waiting` online.

Use cluster context `kind-exam` (environment file `~/fault/env`) with nodes `exam-control-plane` and `exam-worker`. Never clear existing IPAM leases.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

Inside `exam-worker`, interface `flannel.1` has an oversized MTU for IPv4 VXLAN encapsulation. Repair the MTU of interface `flannel.1` on `exam-worker` to the underlay `eth0` MTU minus `50` bytes.

Use cluster context `kind-exam` (environment file `~/fault/env`) with nodes `exam-control-plane` and `exam-worker`. Verify the corrected `flannel.1` MTU directly inside `exam-worker`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

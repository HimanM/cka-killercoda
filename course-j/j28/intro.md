In this two-node `kind` cluster (`exam-control-plane` and `exam-worker`), repair the `flannel.1` interface MTU inside `exam-worker` to equal the underlay MTU minus `50` bytes for IPv4 `VXLAN` encapsulation.

Use cluster context `kind-exam` (environment file `~/fault/env`). Verify the corrected `flannel.1` MTU setting on `exam-worker`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

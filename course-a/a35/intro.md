Using cluster context `kind-exam` (environment file `~/fault/env`), upgrade control-plane node `exam-control-plane` from `v1.37.0` to `v1.37.1` using the binaries `kubeadm.next`, `kubelet.next`, and `kubectl.next` under `/root` inside that node. Keep `exam-worker` at `v1.37.0`, and ensure both nodes are `Ready` and schedulable.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

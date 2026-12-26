The Flannel DaemonSet `kube-flannel-ds` in namespace `kube-flannel` is missing. Restore it using `~/fault/flannel.yaml`, create a new BusyBox Pod named `fresh` in namespace `drill`, and verify cluster DNS resolution from Pod `fresh`.

Use cluster context `kind-exam` (environment file `~/fault/env`) on single node `exam-control-plane`. Keep Pod `probe` in namespace `drill` intact.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

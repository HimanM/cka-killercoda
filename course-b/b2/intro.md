A maintenance action removed the Flannel node-networking DaemonSet after baseline setup, though existing traffic may still work. Reapply `~/fault/flannel.yaml` on cluster context `kind-exam` (environment file `~/fault/env`) without rebuilding the cluster, create a BusyBox Pod named `fresh` in namespace `drill`, and verify DNS resolution from both `probe` and `fresh`.

This single-node `kind` cluster runs only `exam-control-plane` in context `kind-exam` (environment file `~/fault/env`). Restore `kube-flannel-ds` in namespace `kube-flannel` using `~/fault/flannel.yaml`, create Pod `fresh` (image `busybox:1.36`) in namespace `drill`, and verify name resolution from both `probe` and `fresh`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

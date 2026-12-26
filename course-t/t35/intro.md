The API server on `controlplane` became unhealthy after a manifest edit:
- Restore the original probe configuration and API server readiness.
- Keep existing `etcd` data, certificates, and the API endpoint intact (preserved manifests are in `~/cka-recovery`).

Inspect `kubelet` logs and container status on `controlplane` before updating `/etc/kubernetes/manifests/kube-apiserver.yaml`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

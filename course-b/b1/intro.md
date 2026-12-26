Pod networking is down on `controlplane` and `node01`. Reinstall Helm release `cilium` in namespace `kube-system` using `~/network/cilium.tgz` and `~/network/values.yaml`. Keep both original nodes and Pod `probe` in namespace `drill` intact, restore both nodes to `Ready`, and verify DNS resolution of `kubernetes.default.svc.cluster.local` from `probe`.

Work from `controlplane`. Cilium handles Service routing; keep `kube-proxy` absent and preserve the supplied settings.

---

**Disposable two-node lab.** Setup removes Cilium from this session. Ready means both nodes have reported a missing network plugin. The API remains available.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

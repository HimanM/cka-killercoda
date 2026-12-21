#### Pod networking is down on controlplane and node01. Reinstall the cilium Helm release in kube-system using ~/network/cilium.tgz and ~/network/values.yaml. Keep the original nodes and drill/probe. Restore both nodes to Ready and resolve kubernetes.default.svc.cluster.local from the probe.

Use the controlplane terminal. Cilium handles Service routing. Keep kube-proxy absent and preserve the supplied settings.

---

**Disposable two-node lab.** Setup removes Cilium from this session. Ready means both nodes have reported a missing network plugin. The API remains available.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

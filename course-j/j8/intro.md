**Written checkpoint.** No cluster resources are provisioned.

The cluster has no `kube-proxy` Pods. Services work on `controlplane`, while a client on worker `node01` cannot reach a `ClusterIP` even though the backend is healthy.
- Determine how to verify whether `Cilium` handles Service forwarding.

### Question

With Cilium proxy replacement, which DaemonSet should you inspect instead?

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/J8.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

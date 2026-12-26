**Written checkpoint.** No cluster resources are provisioned.

Two Pods (`probe-a` and `probe-b`) in namespace `tools` share the same labels and policies, yet only `probe-b` on worker `node01` cannot resolve `web.shop`, while the application IP works from both and `CoreDNS` replicas are `Ready`.
- Identify the first differing DNS hop.

### Question

The file listing resolvers in a Pod and the conventional DNS Service in kube-system

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/J29.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

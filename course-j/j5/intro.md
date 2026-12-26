**Written checkpoint.** No cluster resources are provisioned.

A deny `NetworkPolicy` was accepted, yet an unauthorized client still receives HTTP `200`, and `Flannel` is running on each node.
- Determine whether the fault is a selector mismatch, another policy, or missing policy enforcement.

### Question

Does standalone Flannel enforce standard NetworkPolicy? Reply yes or no

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/J5.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

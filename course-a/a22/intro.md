**Written checkpoint.** No cluster resources are provisioned.

During a resumed bootstrap, `upload-config` succeeded, but `mark-control-plane` failed to find node `controlplane` while `kubelet` logs `Unauthorized`. Determine what must be verified before resuming.

### Question

Node condition and kubelet service to check before marking the node

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/A22.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

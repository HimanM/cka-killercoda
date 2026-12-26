**Written checkpoint.** No cluster resources are provisioned.

An interrupted kubeadm initialization left a healthy local etcd and static API server Pod; determine how far initialization progressed. On a second host that lost both its CA keys and etcd data, determine why a different recovery decision is required.

### Question

Endpoint for API readiness, then the ConfigMap confirming cluster config upload

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/A16.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

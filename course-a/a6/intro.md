**Written checkpoint.** No cluster resources are provisioned.

Initialize a new control-plane node on `10.0.0.11` using `api.lab:6443` as the stable endpoint and a Pod network CIDR of `10.244.0.0/16` with the supplied CNI manifest, then join one worker node.

### Question

Name the two long kubeadm init flags for the stable address and Pod network

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/A6.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

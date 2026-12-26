**Written checkpoint.** No cluster resources are provisioned.

A control-plane node retains its original CA, etcd data, and confirmed kubeadm configuration, but `/etc/kubernetes/manifests/kube-controller-manager.yaml` is missing. Regenerate only that manifest and identify why broader phases are unsafe here.

### Question

After kubeadm init phase, which two words regenerate only the controller manager?

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/A12.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

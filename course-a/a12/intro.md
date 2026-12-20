## A12 · Choose the narrowest kubeadm phase

**Written checkpoint.** No resources are provisioned.

### A host still has its original CA, etcd data and confirmed configuration. Only kube-controller-manager.yaml is absent. Restore that manifest and explain which other phases could be dangerous here.

### Question

After kubeadm init phase, which two words regenerate only the controller manager?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A12.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

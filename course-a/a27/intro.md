**Written checkpoint.** No cluster resources are provisioned.

After restoring etcd, anonymous bootstrap discovery succeeds, but a new worker still receives an obsolete API endpoint. Identify where kubeadm publishes the discovery kubeconfig before issuing new join commands.

### Question

Discovery ConfigMap followed by its kubeconfig data key

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/A27.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

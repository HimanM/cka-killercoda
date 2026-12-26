**T2 · Repair a crashing API server**

**Written checkpoint.** No cluster resources are provisioned.

The API server repeatedly exits on a single `kubeadm` control-plane node, and its latest log reports a refused connection to `127.0.0.1` on port `2378`.
- Identify the configuration fix needed to restore API access without rebuilding the cluster.

### Question

Confirmed client listener is 2379. Give the corrected complete API server flag

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/T2.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

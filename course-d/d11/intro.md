## D11 · Debug a Pod that cannot fit

**Written checkpoint.** No resources are provisioned.

### A three-replica application has one Pending Pod. The scheduler reports one untolerated taint, one affinity mismatch and one node with insufficient memory. The cluster has 6Gi of unused memory overall.

### Question

Can the scheduler pool memory from different nodes? Give yes/no then the Pod resources field used for fit

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/D11.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

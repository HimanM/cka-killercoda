**Written checkpoint.** No cluster resources are provisioned.

A `3`-replica application has one `Pending` Pod. Scheduler events report an untolerated taint on one node, an affinity mismatch on another, and insufficient memory on a third, even though `6Gi` of unused memory exists across the cluster. Identify whether the scheduler can pool memory across nodes and which Pod resource field it uses for fit.

### Question

Can the scheduler pool memory from different nodes? Give yes/no then the Pod resources field used for fit

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/D11.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

**Written checkpoint.** No cluster resources are provisioned.

Three cluster nodes have distinct hostnames: nodes `one` and `two` carry label `disk=ssd`, while node `three` still carries `disk=hdd` after a confirmed SSD upgrade. A `3`-replica workload requires `disk=ssd` and hard Pod anti-affinity across nodes. Identify which node and label assignment correct the stale hardware inventory while preserving hard separation.

### Question

Which node and label assignment correct the stale hardware inventory?

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/D13.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

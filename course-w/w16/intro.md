**Written checkpoint.** No cluster resources are provisioned.

A node has `3900m` allocatable CPU and `7600Mi` allocatable memory. Existing Pod requests total `2400m` CPU and `4000Mi` memory, which already include `900m` CPU and `1200Mi` memory from the `3` current replicas of the Deployment being resized. Reserve `10%` of the capacity remaining after other workloads, with each replica also running a `20m` CPU and `40Mi` memory sidecar.

Calculate the maximum CPU and memory request for each main container.

### Question

3900m and 7600Mi total. Other apps request 1500m and 2800Mi. Three replicas each need a 20m and 40Mi sidecar. Give main-container budgets with units

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/W16.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

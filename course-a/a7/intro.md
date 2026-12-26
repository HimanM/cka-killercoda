**Written checkpoint.** No cluster resources are provisioned.

A stacked-etcd cluster was initialized with control-plane endpoint `api.lab:6443`. Join two additional control-plane nodes through the existing TCP load balancer and determine how many member failures a three-member etcd cluster tolerates.

### Question

Voters needed for quorum, then simultaneous voter failures tolerated after both joins

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/A7.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

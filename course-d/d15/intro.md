**Written checkpoint.** No cluster resources are provisioned.

Pod `report` is `Pending` in namespace `away`. It has no affinity block, and its selector matches node `one`, which has sufficient CPU, yet scheduler events report existing Pod anti-affinity. Identify the resident Pod, its namespace, and a permitted hostname for `report` when `guard` runs on node `one` and the other host is `two`.

### Question

Name the resident Pod, its namespace and a permitted hostname for the report when the guard is on one and the other host is two

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/D15.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

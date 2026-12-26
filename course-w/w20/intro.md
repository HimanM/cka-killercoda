**Written checkpoint.** No cluster resources are provisioned.

A worker node in pool `compact` has `1000m` of unreserved CPU. A Pod has a main container requesting `100m` CPU, a native sidecar (`initContainers` with `restartPolicy: Always`) requesting `350m` CPU, and a regular init container requesting `800m` CPU.

### Question

Peak CPU with observer first and then with setup first, including units

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/W20.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

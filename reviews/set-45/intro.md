**W21 · Find the CPU added at admission**

**Written checkpoint.** No cluster resources are provisioned.

A `950m` CPU Pod fails to schedule onto an idle `1000m` worker node due to added Pod overhead. In another namespace, a `600m` CPU Pod request is rejected at admission because it exceeds an inherited default limit. Identify the two configuration resource kinds responsible.

### Question

The admitted Pod has overhead and the rejected one inherited a limit. Name the two configuration kinds in order

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/W21.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

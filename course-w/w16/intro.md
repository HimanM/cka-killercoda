## W16 · Calculate two different replica budgets

**Written checkpoint.** No resources are provisioned.

### A request says “reserve 10% of what remains after other workloads.” The node already runs replicas of the Deployment being resized. Decide which requests to subtract and how much the application container can receive.

Use 3900m and 7600Mi allocatable. Existing requests of 2400m and 4000Mi already include 900m and 1200Mi of this app.

### Question

3900m and 7600Mi total. Other apps request 1500m and 2800Mi. Three replicas each need a 20m and 40Mi sidecar. Give main-container budgets with units

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/W16.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

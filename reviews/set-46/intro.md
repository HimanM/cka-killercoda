**X3b · Find the busiest workload accurately**

**Written checkpoint.** No cluster resources are provisioned.

A worker node shows `20%` CPU usage in top metrics, yet the scheduler rejects a new Pod requesting `900m`. Allocatable CPU is `4` cores and existing requests total `3300m`. Explain the rejection.

### Question

Give unused requested capacity then the deficit, in millicores with units

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/X3b.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

**L19a · Drain blocked and high priority waiting**

**Written checkpoint.** No cluster resources are provisioned.

A drain reports a disruption budget violation. Two of three desired replicas are `Ready` and `minAvailable` is two.

### Question

How many disruptions are allowed and how many Ready replicas allow one eviction?

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/L19a.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

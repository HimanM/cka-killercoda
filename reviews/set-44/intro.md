**W8 · Set priority without forcing preemption**

**Written checkpoint.** No cluster resources are provisioned.

A non-preempting `PriorityClass` is needed for Deployment `indexer` in namespace `shop`. Its priority value must be one less than the highest existing non-system `PriorityClass`, where the current user-defined values are `1000` and `9000`.

### Question

Required priority value and preemptionPolicy

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/W8.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

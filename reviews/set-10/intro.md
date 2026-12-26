**D9 · Topology spread and skew arithmetic**

**Written checkpoint.** No cluster resources are provisioned.

Distribute `5` frontend replicas across `2` eligible zones with `maxSkew` `1`, preventing placements that exceed the limit. Existing matching counts are `east=2` and `west=1`. Identify which zone can accept the next Pod and the final counts after `5` replicas.

### Question

Under strict skew one, which zone can accept the next Pod? Give zone and final counts after five, east first

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/D9.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

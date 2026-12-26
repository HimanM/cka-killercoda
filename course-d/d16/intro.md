**Written checkpoint.** No cluster resources are provisioned.

One `index` replica runs in zone `east`, while a second stays `Pending` even though two approved workers are `Ready`. Preserve `maxSkew` `1` across at least `2` zones (`minDomains` `2`). Worker `three` in zone `west` has just been approved and is missing its `approved=yes` label. Identify the global minimum count when only one zone is eligible and the newly approved node name.

### Question

Give the global minimum with only one eligible zone and the newly approved node name

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/D16.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

**X10b · High availability under partial failure**

**Written checkpoint.** No cluster resources are provisioned.

A `3`-voter `etcd` cluster also has `1` learner member, and one voter is unavailable. Determine whether it is safe to restart another healthy voter.

### Question

Is another voter restart safe? Give yes/no and the required number of available voters

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/X10b.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

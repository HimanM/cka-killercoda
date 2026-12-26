**D17 · The tainted zone still counts**

**Written checkpoint.** No cluster resources are provisioned.

Two workers in zone `east` and one in zone `west` match `pool=general`, and the `west` worker carries a taint reserving it for data jobs. A second `ledger` replica cannot tolerate the `west` taint and cannot fit in `east` under `maxSkew` `1`. Identify the topology spread field and value that exclude untolerated tainted nodes while keeping the reservation.

### Question

Give the topology spread field and value that exclude untolerated taints

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/D17.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

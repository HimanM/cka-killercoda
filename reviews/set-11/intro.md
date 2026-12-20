**D17 · The tainted zone still counts**

**Written checkpoint.** No resources are provisioned.

#### Two workers in east and one in west match pool=general. The west worker is reserved for data jobs. A second ledger replica cannot use west and cannot fit in east. Keep the reservation and distribute only across usable zones.

#### Question

Give the topology spread field and value that exclude untolerated taints

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/D17.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

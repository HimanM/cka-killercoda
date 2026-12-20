## m14 · Timed case 14

**Written checkpoint.** No resources are provisioned.

### Make fast the only default StorageClass. Both fast and slow exist. Grow the fast-class shop/orders claim from 5Gi to 8Gi. Preserve the original claim, data and PV. Expansion is supported.

Evidence exercise only. Write your plan on this playground. Do not run host or storage changes here.
Use an existing CSI training environment or plan this case on paper. Initially slow is the sole default, fast allows volume expansion, and shop/orders uses fast. The current 5Gi filesystem is mounted at /data on shop/orders-0. The driver supports online filesystem growth. Capture both UIDs and verify a known data marker first. Never change default classes on a shared cluster for this exercise.

### Question

Give the new sole default class, target claim size and in-Pod command to check mounted capacity

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/m14.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

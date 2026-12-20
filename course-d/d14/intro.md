## D14 · The matching host is tainted

**Written checkpoint.** No resources are provisioned.

### A standalone Pod named api-near requires a Pod with app=batch on the same hostname. The matching batch Pod runs on three, which has team=etl:NoSchedule. Add only the approved exception. Leave the other pending Pod untouched.

### Question

Give the one taint to tolerate and the precise toleration operator

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/D14.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

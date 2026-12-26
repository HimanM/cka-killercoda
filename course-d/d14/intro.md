**Written checkpoint.** No cluster resources are provisioned.

Pod `api-near` requires co-location on the same hostname as a Pod labeled `app=batch`. The matching `batch` Pod runs on node `three`, which carries taint `team=etl:NoSchedule`. Identify the taint to tolerate and the exact toleration operator required.

### Question

Give the one taint to tolerate and the precise toleration operator

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/D14.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

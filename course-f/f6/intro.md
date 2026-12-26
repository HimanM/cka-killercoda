**Written checkpoint.** No cluster resources are provisioned.

Prepare YAML drafts for six independent resources in namespace `shop` (and cluster scope for the PriorityClass): an Ingress using IngressClass `public`, a NodePort Service on node port `30080` selecting `app=web`, a PodDisruptionBudget, a PriorityClass with preemption policy `Never` and value `8999`, a ResourceQuota, and a CronJob running an hourly UTC `date` command.

### Question

Non-preempting policy value, priority and five-field hourly cron expression

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/F6.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

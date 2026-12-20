## N15 · Send canary traffic by header and weight

**Written checkpoint.** No resources are provisioned.

### For store.lab, route requests carrying X-Track equal to preview to canary. Send all other requests to stable and canary in a 9 to 1 ratio. Both Services expose port 80 in shop.

### Question

Give stable and canary weights for non-preview requests, reduced to the smallest integers

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N15.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

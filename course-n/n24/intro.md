**Written checkpoint.** No cluster resources are provisioned.

In namespace `shop`, three Services are needed: one acting as a DNS `CNAME` alias, one providing direct endpoint discovery without a virtual IP, and one provisioning an externally managed cloud load balancer. Identify the Service `type` or `clusterIP` setting for each.

### Question

Service type for a DNS alias, clusterIP value for direct endpoint discovery, then managed external Service type

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/N24.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

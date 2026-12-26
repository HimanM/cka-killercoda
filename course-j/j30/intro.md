**Written checkpoint.** No cluster resources are provisioned.

A developer sees Service `books` in the API, but DNS queries for its exact FQDN return `NXDOMAIN` while another cluster returns a `ClusterIP` for the same setup.
- Determine whether the first cluster lost its DNS records or is configured to hide empty Services.

### Question

CoreDNS kubernetes plugin option returning NXDOMAIN for Services with no ready endpoints

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/J30.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

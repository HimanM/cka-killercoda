**Written checkpoint.** No cluster resources are provisioned.

In namespace `catalog`, one client resolves a Service name directly while another discovers named ports via `SRV` records.
- Determine the `SRV` query owner name for headless Service `peers` and explain what changes when its backing Pod is unready.

### Question

Named port is http over TCP. Give the owner name for the peers SRV query in catalog, cluster domain cluster.local

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/J31.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

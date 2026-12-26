**Written checkpoint.** No cluster resources are provisioned.

A `Gateway` has an assigned address, but proxy requests to `/api/health` return `404` while direct backend requests to `/health` succeed. Identify the HTTP request header used to select the virtual host and the `HTTPRoute` field listing matching hostnames.

### Question

Which HTTP request header selects the virtual host and which route field lists names?

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/N11.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

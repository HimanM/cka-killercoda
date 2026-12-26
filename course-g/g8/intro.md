**Written checkpoint.** No cluster resources are provisioned.

An `HTTPRoute` was accepted by the API server, but no requests reach the backend. Its status reports `Accepted=True` and `ResolvedRefs=False` with reason `BackendNotFound` for `Service` `web`. Identify the backend kind and name to inspect.

Parent status reports `Accepted=True` and `ResolvedRefs=False` with reason `BackendNotFound` for `Service` `web`.

### Question

Accepted=True and ResolvedRefs=False with BackendNotFound for web. Which backend kind and name should be checked?

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/G8.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

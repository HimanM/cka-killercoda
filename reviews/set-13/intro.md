**G6 · Redirects and rewrites in working YAML**

**Written checkpoint.** No cluster resources are provisioned.

In an `HTTPRoute`, configure one rule to redirect HTTP clients to HTTPS (changing the URL seen by the browser) and another rule to rewrite `/app` to `/` before forwarding upstream (preserving the browser URL). Identify the two `HTTPRoute` filter types in order.

### Question

Filter types for client-visible redirection and upstream-only rewriting, in order

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/G6.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

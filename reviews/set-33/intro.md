**N10 · Migrate HTTPS without losing the host**

**Written checkpoint.** No cluster resources are provisioned.

Migrate an `Ingress` for `store.lab` path `/api` with TLS `Secret` `store-tls` to `Gateway` `edge` in namespace `shop`. Terminate TLS on the HTTPS listener and redirect HTTP clients to HTTPS while preserving the path and certificate.

### Question

TLS termination mode and Gateway API redirect filter

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/N10.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

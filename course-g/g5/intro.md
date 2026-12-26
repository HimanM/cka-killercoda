**Written checkpoint.** No cluster resources are provisioned.

Migrate `app.example.com` path `/app` from an existing `Ingress` to `Gateway` `edge` in namespace `cka-gw` by terminating TLS on the `Gateway` listener using `Secret` `edge-tls`, while preserving Service `web` and the original `Ingress`.

### Question

TLS listener mode and secret reference array key

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/G5.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

**Written checkpoint.** No cluster resources are provisioned.

Configure a `Gateway` using `GatewayClass` `cka-eg` to listen on port `80` for host `app.example.com`, and a route resource in namespace `cka-gw` forwarding requests for `app.example.com` to Service `web` on port `80`.

### Question

Listener protocol and route kind

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/G2.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

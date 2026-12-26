**Written checkpoint.** No cluster resources are provisioned.

On an `HTTPRoute` attached to `Gateway` `edge` for host `app.example.com` in namespace `cka-gw`, configure rules to match `/health` only, route header `X-Version: beta` to `canary`, and split traffic `80`/`20` between `web` and `canary`. Identify the path match type for `/health` only and the field for proportional backend weighting.

### Question

Path match type for /health only, then the field for proportional backend distribution

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/G4.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

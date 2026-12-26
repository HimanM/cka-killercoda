**Written checkpoint.** No cluster resources are provisioned.

Three backend Deployments (`web`, `api`, and `canary`) in namespace `cka-gw` use the same `nginx` image, and traffic must be verified through a `Gateway` backed by Envoy Gateway (`GatewayClass` `cka-eg`). Determine how to distinguish which backend handled a request.

### Question

Three response body markers to distinguish backends, in prompt order

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/G1.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

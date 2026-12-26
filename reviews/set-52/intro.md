**m10 · Timed case 10**

**Written checkpoint.** No cluster resources are provisioned.

On GatewayClass `public`, build Gateway `edge` and an HTTPRoute in namespace `shop` for `store.lab` path `/api` targeting Service `api` in namespace `shop` on port `80`. Preserve the URL path and demonstrate a successful response.

Use the supplied scenario evidence. No Gateway controller is required.

### Question

Name the two Gateway API kinds to create and the backend Service port

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/m10.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

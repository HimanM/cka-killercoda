**J11 · Applications cannot resolve names**

**Written checkpoint.** No cluster resources are provisioned.

Clients cannot resolve `kubernetes.default.svc.cluster.local`, while a direct connection to the API server address succeeds.
- Use the observed symptoms to diagnose the name resolution failure.

### Question

The server sends an unanswered request back to itself. Name the plugin that detects this and the stanza controlling upstream destinations.

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/J11.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

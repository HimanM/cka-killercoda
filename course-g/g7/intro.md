**Written checkpoint.** No cluster resources are provisioned.

An `HTTPRoute` in namespace `apps` needs to attach to listener `http` on `Gateway` `edge` in namespace `cka-gw` and forward to Service `web` in namespace `cka-gw`. Only namespaces labeled `gateway-access=allowed` may attach. Identify the listener field controlling cross-namespace route attachment and the resource kind authorizing cross-namespace backend references.

### Question

Name the listener field enabling cross-namespace routes and the kind authorizing backend access

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/G7.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

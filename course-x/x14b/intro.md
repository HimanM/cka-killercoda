**Written checkpoint.** No cluster resources are provisioned.

A newly added sidecar container fails with address already in use even though each container has a different name. Both processes bind `0.0.0.0:8080`.

### Question

Can both processes independently bind that socket by default? Give yes/no and the conflicting port

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/X14b.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

**X14a · Localhost or the Pod network?**

**Written checkpoint.** No cluster resources are provisioned.

A health request from container `app` to `127.0.0.1:8080` succeeds, and a sidecar in the same Pod can reach it on `localhost`, but a different Pod cannot connect to the server's Pod IP.

### Question

Which IPv4 bind address exposes the listener on all interfaces?

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/X14a.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

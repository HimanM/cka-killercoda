**Written checkpoint.** No cluster resources are provisioned.

The frontend Service exposes port `80` and forwards to `8080`, while an ingress NetworkPolicy permits only TCP port `80` on the server Pods. Direct access to `8080` fails from an otherwise eligible Pod.

### Question

Transport and port to allow at the server Pod

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/X15b.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

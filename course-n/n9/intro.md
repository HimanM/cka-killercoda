**Written checkpoint.** No cluster resources are provisioned.

Gateway `edge` is in namespace `edge`, `HTTPRoute` `store` is in namespace `shop`, and backend Service `orders` is in namespace `data`. Identify which namespace controls route attachment and which namespace must host the `ReferenceGrant` for the backend Service.

### Question

Give the namespace that controls attachment, then the namespace hosting the required ReferenceGrant

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/N9.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

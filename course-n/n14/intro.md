**Written checkpoint.** No cluster resources are provisioned.

Direct Pod requests succeed, but `NodePort` traffic fails only when sent to a node with no local backend Pod. Identify the Service `externalTrafficPolicy` value that restricts forwarding to node-local endpoints.

### Question

Give the externalTrafficPolicy value that excludes remote endpoints

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/N14.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

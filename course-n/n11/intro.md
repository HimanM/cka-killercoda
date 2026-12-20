## N11 · Debug a Gateway from its status

**Written checkpoint.** No resources are provisioned.

### The Gateway has an address. Requests return 404 through the proxy, but direct requests to the backend at /health succeed. The public URL must remain /api/health.

### Question

Which HTTP request header selects the virtual host and which route field lists names?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N11.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

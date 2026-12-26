**Written checkpoint.** No cluster resources are provisioned.

A log agent must run one Pod on every eligible Linux node (`kubernetes.io/os=linux`), and a database requires stable per-replica network identities and separate persistent volume claims. Identify the appropriate Kubernetes controller kind for each workload.

### Question

Controller for per-node placement, then controller for stable replicas

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/W11.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

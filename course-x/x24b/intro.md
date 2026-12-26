**Written checkpoint.** No cluster resources are provisioned.

In namespace `dev`, a ReplicaSet reports a `restricted` Pod Security admission violation. The application runs as UID `1000` and needs no extra capabilities. Determine what changes belong in the Pod template.

### Question

Give the seccomp profile, dropped capability set and allowPrivilegeEscalation value

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/X24b.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

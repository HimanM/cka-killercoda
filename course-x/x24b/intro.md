## X24b · Place replicas without violating admission

**Written checkpoint.** No resources are provisioned.

### B   In dev a ReplicaSet reports a restricted Pod Security violation. The application runs as UID 1000 and needs no extra capabilities. What changes belong in the template?

### Question

Give the seccomp profile, dropped capability set and allowPrivilegeEscalation value

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X24b.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

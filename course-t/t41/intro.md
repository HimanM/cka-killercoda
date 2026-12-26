Pod `ci-runner` in namespace `ci-audit` runs under ServiceAccount `runner` and must list Pods in `ci-audit`, but its logs report authorization errors.

- Grant the minimal namespaced RBAC permissions required so `ci-runner` succeeds.
- Do not use wildcard verbs or resources, do not grant Secret access, and do not create cluster-wide grants.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

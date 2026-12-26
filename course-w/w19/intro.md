Create Pod `report` in namespace `restricted7` with container `report` using image `busybox:1.36` running for `3600` seconds:
- Comply with the namespace `restricted` Pod Security Standard without modifying namespace labels.
- Run as non-root UID `10001` with `seccompProfile` `RuntimeDefault`, `allowPrivilegeEscalation: false`, and all capabilities dropped (`ALL`).

Keep `pod-security.kubernetes.io/enforce=restricted` on namespace `restricted7`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

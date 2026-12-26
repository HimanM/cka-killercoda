Deployment `reader` in namespace `placement` cannot schedule. Update it to require placement on the same host (`kubernetes.io/hostname`) as a Pod labeled `role=cache` in namespace `placement` using `matchLabels`.
- Preserve the replica count of `reader` and leave the existing `cache` Pod intact.
- Do not hard-code a node name or modify any node.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

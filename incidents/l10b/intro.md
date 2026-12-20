## L10b · Binding failure or mount failure

### Repair 16   /   The claim is Bound. The container remains in ContainerCreating with FailedMount.

Restore the missing config volume source in shop. Make the reports Pod read prod from /config/mode. Preserve the bound PVC and its mount.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

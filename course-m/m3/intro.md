## m3 · Timed case 03

### Grant mira get and list on Pods and get on Pod logs in shop. Verify both log and list access. Check that deleting Pods, reading Secrets and listing Pods in data remain denied.

Grant permissions to mira only in shop. The shop and data namespaces are ready. Assume mira has no existing grants. The admin may impersonate mira.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

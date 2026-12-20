## A29 · Grant access from a different namespace

### The ServiceAccount reader already exists in ui. Permit it to list Pods in shop and read a known Pod’s log through the API. Do not grant get on Pods, read access elsewhere or access to Secrets. No prior grants exist.

ServiceAccount ui/reader is ready. Keep the grant inside shop.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

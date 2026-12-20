## L10a · Binding failure or mount failure

### Repair 15   /   Claim reports is Pending. Its class delays binding and a consumer names a node directly.

In shop replace the reports Pod using nodeSelector for the worker hostname. Keep PVC reports, its class and the mount at /reports. Use ~/reports.yaml as a starting point.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

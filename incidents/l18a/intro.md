## L18a · Argo CD packaging decisions

### Repair 26   /   Release cd is deployed but the requested number of server replicas is missing. The team used an unrecognized values key.

Repair release cd in shop from ~/chart. Use the chart’s recognized key for three server replicas. Verify Helm state and Ready replicas.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

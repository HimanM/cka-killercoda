## L18b · Argo CD packaging decisions

### Repair 29   /   Render the chart with existing CRDs managed separately. A previous render still contains a CustomResourceDefinition.

Adapted lab. Render ~/chart as cd in shop to ~/render.yaml. Omit the CRD but retain the Deployment. Inspect both the crds directory and the chart values.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

Render the Helm chart in `~/chart` as release `cd` in namespace `shop` to `~/render.yaml`, omitting the `CustomResourceDefinition` while retaining Deployment `server`.

Inspect `~/chart/values.yaml` and `~/chart/templates` to omit the templated CRD during rendering.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

Using the Kustomize base under `~/cka-mock/05/base`, create an overlay at `~/cka-mock/05/overlays/prod` without modifying `base`:
- Set the namespace to `prod`, scale Deployment `web` to `4` replicas, and update the `nginx` image to `nginx:1.28`.
- Render the complete overlay output and save it to `/tmp/prod.yaml`.

Work from `~/cka-mock/05` and leave `base` unchanged.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

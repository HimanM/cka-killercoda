Update Kustomize overlay `~/cka-mock/05/overlays/prod` without modifying `base`:
- Keep `4` replicas of Deployment `web` in namespace `prod`, image `nginx:1.28`, the `200m` CPU request on container `nginx`, and the generated `MODE=prod` ConfigMap `runtime` reference.
- Add a `256Mi` memory limit to container `nginx`.
- Render the overlay and save it to `/tmp/final.yaml`.

Work from `~/cka-mock/05` and modify only `overlays/prod`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

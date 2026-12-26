Configure the Kustomize overlay at `~/cka-mock/05/overlays/prod` without modifying `base`:
- Keep `4` replicas of Deployment `web` in namespace `prod` using image `nginx:1.28`.
- Set a `200m` CPU request on container `nginx` without disturbing any other containers.
- Generate ConfigMap `runtime` with literal `MODE=prod` and inject it into container `nginx`.
- Save the rendered manifest to `/tmp/prod.yaml`.

Work from `~/cka-mock/05` and build `overlays/prod`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

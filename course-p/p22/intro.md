Repair Kustomize overlay `~/cka-mock/05/overlays/miss` without modifying `base`:
- Ensure container `nginx` has a `256Mi` memory limit while preserving its `200m` CPU request, the generated `MODE=prod` ConfigMap reference, `4` replicas, and image `nginx:1.28`.
- Save the corrected render to `/tmp/after.yaml`.

Work from `~/cka-mock/05` and repair `overlays/miss`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

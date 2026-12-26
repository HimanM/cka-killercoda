Using `~/cka-mock/05/base` along with `west/service.yaml` and `west/env.yaml` in `~/cka-mock/05/west`:
- Configure `west/kustomization.yaml` to render Deployment `west-web` and Service `west-web` in namespace `dev`, leaving `base` and both `app=web` selectors unchanged.
- Add label `team=orders` to the Pod template.
- Generate ConfigMap `flags` with `COLOR=blue` and populate `HOST` from the final Service name via replacement.
- Save the rendered manifest to `/tmp/blue.yaml`.

Work from `~/cka-mock/05` and save the complete output of overlay `west` to `/tmp/blue.yaml`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

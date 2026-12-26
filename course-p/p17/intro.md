Using the Kustomize base under `~/cka-mock/05/base`, build an overlay at `~/cka-mock/05/west` without modifying `base`:
- Produce Deployment `west-web` and a matching Service `west-web` in namespace `dev`, keeping selector `app=web` on both.
- Add label `team=orders` to the Pod template without altering selectors.
- Generate ConfigMap `flags` with `COLOR=blue` and import it via `envFrom` on container `nginx`.
- Populate environment variable `HOST` on container `nginx` from the final Service name using a Kustomize replacement.

Work from `~/cka-mock/05` and build overlay `west` with `COLOR=blue`, `envFrom`, and a `replacements` rule setting `HOST` from the final Service name.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

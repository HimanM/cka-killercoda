Using the local Helm chart `~/cka-mock/release/agent` and values file `~/cka-mock/release/lab.yaml`, install release `pilot` in namespace `ops` with `2` replicas and image `nginx:1.28`.
- Upgrade release `pilot` in namespace `ops` to image `nginx:1.29` without referencing `lab.yaml` during the upgrade.
- Preserve the `2` replicas.

Work from `~/cka-mock/release` and advance release `pilot` to revision `2`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

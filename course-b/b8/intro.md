In namespace `courier-lab`, Helm release `courier` was installed from the wrong chart. Uninstall release `courier`, then install the supplied chart `~/cka-mock/release/agent` as release `courier` in namespace `courier-lab` using values file `~/cka-mock/release/lab.yaml` with `image.tag` set to the string `1.29`. Keep the namespace and verify that `2` replicas are available.

Work from `~/cka-mock/release` and inspect the existing release before uninstalling it.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

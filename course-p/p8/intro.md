Using the local Helm chart `~/cka-mock/release/agent`:
- Install release `scout` in namespace `tools` using values file `~/cka-mock/release/lab.yaml`.
- Upgrade `scout` in namespace `tools` to image tag `1.28`, then roll back to revision `1`.
- Verify the final image and Helm revision history.

Work from `~/cka-mock/release` and preserve Helm revision history.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

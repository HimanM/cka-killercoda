Render Helm chart `argo/argo-cd` version `10.20.12` for release `fleet` in namespace `ops` and save to `/tmp/fleet.yaml`. No CRDs may appear, and leave the release list unchanged.

Use the supplied chart archive `~/cka-mock/argo-cd-10.20.12.tgz` in place of the repository reference. Verification checks the complete resource inventory and the Helm release list in namespace `ops`. Do not install anything.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

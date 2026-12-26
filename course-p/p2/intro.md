Existing Argo CD CRDs are managed by another team. Render the local Helm chart archive `~/cka-mock/argo-cd-10.20.12.tgz` as release `fleet` in namespace `ops` and save the output to `/tmp/fleet.yaml`.
- Exclude all `CustomResourceDefinition` objects from the rendered manifest.
- Do not install the release.

Use the supplied chart archive `~/cka-mock/argo-cd-10.20.12.tgz` for release `fleet` in namespace `ops`. Do not install the release.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

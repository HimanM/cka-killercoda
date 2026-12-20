## P2 · Argo CD without duplicate CRDs

### Existing Argo CD CRDs are managed by another team. Render argo/argo-cd chart 10.20.12 as fleet in ops at /tmp/fleet.yaml. Exclude all CRDs. Do not install the release.

Use the supplied ~/cka-mock/argo-cd-10.20.12.tgz in place of the repository reference. Check compares the complete resource inventory and the release list in ops. Do not install anything.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

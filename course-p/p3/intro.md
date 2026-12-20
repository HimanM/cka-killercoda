## P3 · Repair a failed Helm revision

### An upgrade of scout in tools selected a nonexistent image tag. Restore the known good revision 3 and preserve the release. A similarly named release exists in dev.

In tools, restore scout revision 3 via Helm rollback. Preserve both Deployment UIDs and the untouched dev release. Check grades Helm history and the live template. Inspect Pod readiness separately.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

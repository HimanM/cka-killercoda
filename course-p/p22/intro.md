## P22 · A patch succeeds without matching anything

### In ~/cka-mock/05/overlays/miss the production overlay should set a 256Mi memory limit on nginx. Its CPU request must stay at 200m. The build and server dry run both succeed. Find the missing limit without editing the base.

Use ~/cka-mock/05. Repair overlays/miss. Preserve the existing ConfigMap reference, replicas and image. Save the corrected render in /tmp/after.yaml.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

## L23a · The base image survives an overlay

### Repair 43   /   A dev overlay should emit west-web in dev using nginx:1.29. It still emits shop and nginx:1.27.

Adapted lab. Fix ~/west so kubectl kustomize ~/west emits dev/west-web using nginx:1.29. Preserve ~/base.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

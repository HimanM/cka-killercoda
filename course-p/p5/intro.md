## P5 · Patch one container and generate config

### Extend the previous production overlay. Set a 200m CPU request for nginx and inject MODE=prod from a generated ConfigMap. Keep other containers and the shared base intact.

From ~/cka-mock/05 extend overlays/prod. Keep four replicas of nginx:1.28 in prod. Use ConfigMap runtime and save the render to /tmp/prod.yaml.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

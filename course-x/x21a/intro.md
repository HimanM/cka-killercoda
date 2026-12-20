## X21a · Update a key without exposing a Secret

### A   The shop/checkout Deployment consumes several settings. Add only MODE from ConfigMap settings to container app. Do not import other keys.

ConfigMap settings and Deployment checkout exist. Edit container app.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

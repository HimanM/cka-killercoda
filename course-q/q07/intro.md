## q7 · Application repair

**Namespace** `repair`

### Change mode ConfigMap key MODE to prod. Inject only that key as MODE into the nginx container of Deployment web via configMapKeyRef. No literal values. Verify the new environment.

Keep the original web Deployment and clients. Verify the intended behavior in addition to the object.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

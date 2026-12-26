In namespace `shop`, repair Ingress `store` so host `store.lab` with path `/store` (`Prefix`) routes to Service `web` on port `80`, preserving the `other.lab` rule. Also repair the selector on Service `web` so it matches Pod `web`.

This is an Ingress and Service backend exercise; no external Ingress controller is assumed.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

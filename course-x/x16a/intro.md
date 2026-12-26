Expose Deployment `web` in namespace `shop` through a provider-managed `LoadBalancer` Service named `web-lb` on port `443` targeting port `8443`. Keep the existing Service untouched and save the manifest to `~/lb.yaml` before applying.

Save `~/lb.yaml` and create Service `web-lb` in namespace `shop`. External address allocation is outside this check.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

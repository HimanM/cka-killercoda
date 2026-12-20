## X16a · Expose a backend or alias another name

### A   Publish shop/web through a provider-managed load balancer named web-lb, port 443 to a TLS listener on 8443. Keep the existing Service untouched and save a draft before applying.

Save ~/lb.yaml and create web-lb. External address allocation is outside this check.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

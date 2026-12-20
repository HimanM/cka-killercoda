## m15 · Timed case 15

### From tools/probe only api.shop resolves. Repair HEALTH_URL in tools/probe-client to use the full /health URL. Verify HTTP from probe. Keep CoreDNS unchanged.

Check the new Deployment template and make the HTTP call from probe. Wait for api, probe and probe-client. There is no api Service in tools. Read HEALTH_URL before editing.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

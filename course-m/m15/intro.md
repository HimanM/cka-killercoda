From Pod `probe` in namespace `tools`, only `api.shop` resolves. Repair `HEALTH_URL` in Deployment `probe-client` in namespace `tools` to use the full `/health` URL, verify HTTP from `probe`, and keep CoreDNS unchanged.

Read `HEALTH_URL` before editing, update Deployment `probe-client` in namespace `tools`, and test HTTP from Pod `probe`. Wait for `api`, `probe`, and `probe-client`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

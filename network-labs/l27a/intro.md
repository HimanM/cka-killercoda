Service `catalog` in namespace `shop` selects `track=old` while Pod `catalog` has label `track=stable`. Repair the existing Service `catalog` selector without recreating it and preserve port `80`.

Verify connectivity to Service `catalog` in namespace `shop` from Pod `probe` in namespace `tools`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

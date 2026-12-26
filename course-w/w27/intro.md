Deployment `report` in namespace `studio` fails to start its Pod:
- Update container `app` to reference key `address` from `ConfigMap` `settings` for `DB_HOST`, and key `password` from `Secret` `login` for `DB_PASS`.
- Preserve `TZ`, `ConfigMap` `settings`, `Secret` `login`, and Deployment `report`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

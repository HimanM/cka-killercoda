Move the literal `DB_HOST` and `DB_PASS` environment variables from container `app` in Deployment `report` in namespace `studio` into `Secret` `login` in namespace `studio`:
- Store both values under keys `DB_HOST` and `DB_PASS` in `Secret` `login`, and reference them via individual `secretKeyRef` entries in Deployment `report`.
- Preserve `TZ` and the original lab values.
- Save the exact decoded `DB_PASS` value to `~/password.txt` with no trailing newline.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

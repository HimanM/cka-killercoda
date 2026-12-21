#### Move DB_HOST and DB_PASS from studio/report’s app container to same-named keys in Secret login. Use individual secretKeyRef entries. Keep TZ and original values. Save only the decoded DB_PASS bytes to ~/password.txt without a newline. Use the dummy lab credentials only.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

## S6 · One claim for each stable replica

### Create a two-replica StatefulSet data/ledger and its headless Service ledger. Use app=ledger for both selectors. Expose port 80 as http.

Run nginx:1.27 in container server. Each replica needs a separate 2Gi ReadWriteOnce claim from template files, class fast, mounted at /data. Only the definitions are graded.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

## T20 · When snapshot status hides damage

Native two-node lab. Compare before.db and second.db in /var/backups/cka against trusted.sha256. Copy only the verified snapshot to selected.db.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T20`. Read the prompt again with `cat ~/T20.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare the complete files. The table describes the database.

</details>

<details><summary>Solution and commands</summary>

```bash
cd /var/backups/cka
etcdutl snapshot status before.db -w table
etcdutl snapshot status second.db -w table
cat trusted.sha256
sha256sum before.db second.db
cp before.db selected.db
```{{copy}}

In this fixture only before.db matches the trusted SHA-256 digest. A byte changed in the other file’s appended checksum.

</details>

Terminal help: `startexam help T20`

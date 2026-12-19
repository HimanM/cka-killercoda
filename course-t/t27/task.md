## T27 · Only the stopped member’s database survives

Native two-node lab. Use the offline training copy /var/backups/cka/offline.db. Verify offline.sha256 and recover into trial there. Never switch the live cluster.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T27`. Read the prompt again with `cat ~/T27.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Only this documented raw copy has no snapshot footer.

</details>

<details><summary>Solution and commands</summary>

```bash
cd /var/backups/cka
sha256sum -c offline.sha256
etcdutl snapshot status offline.db -w table
etcdutl snapshot restore offline.db --skip-hash-check --data-dir=trial
etcdutl snapshot status trial/member/snap/db -w table
```{{copy}}

Stop if the trusted checksum fails. Never bypass a validation failure on a snapshot made by etcdctl.

</details>

Terminal help: `startexam help T27`

## T20 · When snapshot status hides damage

Native two-node lab. Compare before.db and second.db in /var/backups/cka against trusted.sha256. Copy only the verified snapshot to selected.db.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T20`. Read the prompt again with `cat ~/T20.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare the complete files. The table describes the database.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Distinguish a live snapshot from a copied backend. Inspect status first, then test recovery into a new directory. Only a successful restore and expected data prove the backup is usable.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `etcdutl`. Check version-specific flags with etcdctl or etcdutl help on the host.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
cd /var/backups/cka
etcdutl snapshot status before.db -w table
etcdutl snapshot status second.db -w table
cat trusted.sha256
sha256sum before.db second.db
cp before.db selected.db
```{{copy}}

In this fixture only before.db matches the trusted SHA-256 digest. A byte changed in the other file’s appended checksum.

**Distinguish the client listener from the peer listener**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
command:
  - etcd
  - --name=cp1
  - --listen-client-urls=https://127.0.0.1:2379
  - --listen-peer-urls=https://10.0.0.11:2380
```

</details>

Terminal help: `startexam help T20`

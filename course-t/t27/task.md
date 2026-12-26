Verify `/var/backups/cka/offline.db` against `/var/backups/cka/offline.sha256` and perform an offline restore into `/var/backups/cka/trial`. Never switch the live cluster to that directory.

Keep `/var/lib/etcd` and the running cluster unchanged.

Select **Check** when finished.

<details><summary>Tip</summary>

Only this documented raw copy has no snapshot footer.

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
sha256sum -c offline.sha256
etcdutl snapshot status offline.db -w table
etcdutl snapshot restore offline.db --skip-hash-check --data-dir=trial
etcdutl snapshot status trial/member/snap/db -w table
```{{copy}}

Stop if the trusted checksum fails. Never bypass a validation failure on a snapshot made by etcdctl.

**Follow the volume name from container to host**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
containers:
  - name: etcd
    volumeMounts:
      - name: etcd-data
        mountPath: /var/lib/etcd
volumes:
  - name: etcd-data
    hostPath:
      path: /var/lib/etcd-restored
```

</details>

Terminal help: startexam help T27

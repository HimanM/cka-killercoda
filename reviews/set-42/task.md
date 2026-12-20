## T20 · When snapshot status hides damage

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Two files have the same size, reported revision, key count and displayed hash. The backup directory contains a trusted checksum for the original. Which evidence can distinguish the files before a cutover?

**Question**

Command and flag to verify a saved SHA-256 checklist

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T20.answer`

Select **Check** after solving. For details run `verifyexam T20`. Read the prompt again with `cat ~/T20.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A live snapshot saved through etcdctl carries an integrity checksum. A copied member/snap/db may lack it and omit recent WAL data. Never use --skip-hash-check to force a damaged live snapshot through validation.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Distinguish a live snapshot from a copied backend. Inspect status first, then test recovery into a new directory. Only a successful restore and expected data prove the backup is usable.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `etcdutl`. Check version-specific flags with etcdctl or etcdutl help on the host.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T20.answer`

```plain
sha256sum -c
```{{copy}}

**Read the file without touching the live member**

```bash
cd /var/backups/cka
sha256sum -c may.sha256
sha256sum may.db damaged.db
etcdutl snapshot status may.db -w table
etcdutl snapshot status damaged.db -w table
```{{copy}}

Use the trusted expected checksum and filename. If verification fails, stop using that copy. A freshly generated checksum can identify future changes but cannot establish what the original file contained.

**Observed in a disposable etcd 3.7.0 experiment**

Evidence · What happened  

Original snapshot · Status showed hash 87d925a3, revision 212, 198 keys and a rounded size of 250 kB.  

Damaged copy · A single byte of the appended checksum differed. Both status tables still showed the same database hash, revision and key count.  

Restore attempt on the copy · etcdutl stopped with an expected sha256 mismatch. The damaged file was never started.  

Restore from the original · The integrity check passed. A fresh member started with the expected revision bump. T22 verifies the Kubernetes data.  

**Optional restore rehearsal in an isolated location**

```bash
umask 077
test ! -e /var/backups/cka/check-may
etcdutl snapshot restore may.db --data-dir /var/backups/cka/check-may
```{{copy}}

Proceed only if the path does not exist and the protected filesystem has capacity. This creates an offline test directory with default membership. Never point the real static Pod at it. T5 covers deployment-specific restore settings.

A live snapshot saved through etcdctl carries an integrity checksum. A copied member/snap/db may lack it and omit recent WAL data. Never use --skip-hash-check to force a damaged live snapshot through validation.

</details>

Terminal help: `startexam help T20`

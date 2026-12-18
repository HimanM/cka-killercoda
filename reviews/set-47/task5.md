## X9b · Maintain a cluster without losing evidence

B   A saved etcd snapshot is present but the operator cannot establish whether it predates an accidental deletion. Determine what is safe to conclude.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Can a successful status check alone prove the deleted data exists? Answer yes or no

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X9b.answer`

Select **Check** after solving. For details run `verifyexam X9b`. Read the prompt again with `cat ~/X9b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Snapshot verification answers whether a file is consistent. Only a recovered state check answers whether it contains the object you need.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/X9b.answer`

```plain
no
```{{copy}}

**Answer B   Separate integrity from history**

```bash
cd /var/backups/cka
sha256sum -c before.sha256
etcdutl snapshot status before.db -w table
stat before.db
```{{copy}}

Compare with the protected backup record and the known deletion revision or audit timestamp. A copied file can have a new modification time. The internal revision alone cannot identify a wall-clock time. Use an isolated restore and query a known marker using T7 and T12 before deciding to roll back.

Snapshot verification answers whether a file is consistent. Only a recovered state check answers whether it contains the object you need.

</details>

Terminal help: `startexam help X9b`

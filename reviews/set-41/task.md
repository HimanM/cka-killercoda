## T14 · Understand a NOSPACE alarm

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The API can read existing objects but new writes intermittently fail. The API log contains “database space exceeded.” Host free disk space is ample. Diagnose the difference between a full backend quota and a full filesystem.

**Question**

etcd alarm name for quota exhaustion, then the maintenance operation that returns unused space to the filesystem

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T14.answer`

Select **Check** after solving. For details run `verifyexam T14`. Read the prompt again with `cat ~/T14.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Do not delete files under member/snap or member/wal to reclaim space. Database maintenance and filesystem cleanup solve different problems.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read alarms and database size. Deleting keys creates revisions and may leave allocated space unchanged. Compact old history and reclaim space before disarming the alarm and proving a small write.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `etcdctl`. Check version-specific flags with etcdctl or etcdutl help on the host.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T14.answer`

```plain
NOSPACE defrag
```{{copy}}

**Inspect both budgets**

```bash
df -h /var/lib/etcd
df -i /var/lib/etcd
etcdctl alarm list
etcdctl endpoint status --cluster -w table
etcdctl endpoint status -w json
grep -E -- 'quota-backend-bytes|auto-compaction' \
  /etc/kubernetes/manifests/etcd.yaml
```{{copy}}

Use T4’s credentials. Compare dbSize with dbSizeInUse and the configured quota. A large gap means reusable pages exist in the database file. If both approach the limit, inspect history growth and live data. An alarm on one member can affect writes cluster-wide.

**Worked maintenance sequence**

In a single-member practice lab, take and verify a backup elsewhere. Replace REVISION with an approved history cutoff. Compaction discards history. Defrag temporarily blocks operations.

```bash
etcdctl compact REVISION
etcdctl defrag
etcdctl endpoint status -w json
# Only after reducing usage below the quota
etcdctl alarm disarm
etcdctl alarm list
etcdctl endpoint health
```{{copy}}

Compaction removes older key revisions. Defragmentation returns free pages to the filesystem. For HA, use the supported maintenance plan and defragment one endpoint at a time. Check availability between members. If live data itself exceeds the budget, address the data growth first.

**Confirm recovery**

Read back any object whose write returned a quota error before retrying it. A write can have committed despite the returned error. Confirm alarms have cleared and a controlled API write now succeeds.

Do not delete files under member/snap or member/wal to reclaim space. Database maintenance and filesystem cleanup solve different problems.

</details>

Terminal help: `startexam help T14`

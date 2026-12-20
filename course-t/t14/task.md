## T14 · Understand a NOSPACE alarm

Native two-node lab. A dedicated etcd member on 127.0.0.1:16379 has a real quota alarm. Only scratch is disposable. Keep marker, recover writes and put write-test=ok. Stay off the Kubernetes datastore.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T14`. Read the prompt again with `cat ~/T14.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect the alarm and current revision. Free data before disarming.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read alarms and database size. Deleting keys creates revisions and may leave allocated space unchanged. Compact old history and reclaim space before disarming the alarm and proving a small write.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `etcdctl`. Check version-specific flags with etcdctl or etcdutl help on the host.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
etcdctl --endpoints=127.0.0.1:16379 alarm list
etcdctl --endpoints=127.0.0.1:16379 del scratch
etcdctl --endpoints=127.0.0.1:16379 endpoint status -w json
etcdctl --endpoints=127.0.0.1:16379 compact REVISION
etcdctl --endpoints=127.0.0.1:16379 defrag
etcdctl --endpoints=127.0.0.1:16379 alarm disarm
etcdctl --endpoints=127.0.0.1:16379 put write-test ok
```{{copy}}

Replace REVISION with the header revision after deletion. Defragmentation can block requests. Only the isolated training member is in scope.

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

Terminal help: `startexam help T14`

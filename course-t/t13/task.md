## T13 · Choose repair, replacement or restore

Native two-node lab. A separate three-member training store listens at 127.0.0.1 on ports 16379, 16389 and 16399. Member lab2 is down. Prove quorum by writing evidence=committed and save quorum.db in /root/cka-recovery. Preserve all members.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T13`. Read the prompt again with `cat ~/T13.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Target the training ports only. Two members can still commit.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Count voting members and exclude learners. A majority of the configured voters must agree to commit. Prove a write and retain a backup before considering a membership change.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `member`. Check version-specific flags with etcdctl or etcdutl help on the host.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
etcdctl --endpoints=127.0.0.1:16379 member list -w table
etcdctl --endpoints=127.0.0.1:16379,127.0.0.1:16389,127.0.0.1:16399 endpoint health
etcdctl --endpoints=127.0.0.1:16379 put evidence committed
cd /root/cka-recovery
etcdctl --endpoints=127.0.0.1:16379 snapshot save quorum.db
etcdutl snapshot status quorum.db -w table
```{{copy}}

One endpoint fails. A successful write proves a majority is working. Preserve a fresh snapshot before planning replacement.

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

Terminal help: `startexam help T13`

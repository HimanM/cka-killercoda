## T13 · Choose repair, replacement or restore

Native two-node lab. A separate three-member training store listens at 127.0.0.1 on ports 16379, 16389 and 16399. Member lab2 is down. Prove quorum by writing evidence=committed and save quorum.db in /root/cka-recovery. Preserve all members.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T13`. Read the prompt again with `cat ~/T13.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Target the training ports only. Two members can still commit.

</details>

<details><summary>Solution and commands</summary>

```bash
etcdctl --endpoints=127.0.0.1:16379 member list -w table
etcdctl --endpoints=127.0.0.1:16379,127.0.0.1:16389,127.0.0.1:16399 endpoint health
etcdctl --endpoints=127.0.0.1:16379 put evidence committed
cd /root/cka-recovery
etcdctl --endpoints=127.0.0.1:16379 snapshot save quorum.db
etcdutl snapshot status quorum.db -w table
```{{copy}}

One endpoint fails. A successful write proves a majority is working. Preserve a fresh snapshot before planning replacement.

</details>

Terminal help: `startexam help T13`

## T29 · Transfer leadership without losing quorum

A separate three-voter store runs on 127.0.0.1 at ports 16379, 16389 and 16399. Transfer leadership to a different healthy voter. Preserve all members and marker=before. Commit handoff=done after the transfer. Never use the kubeadm store on 2379.

Select **Check** after solving. For details run `verifyexam T29`. Read the prompt again with `cat ~/T29.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A client URL, a peer URL and a member ID identify different things. Use only the three supplied client endpoints. Keep the membership unchanged.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare member IDs, health and applied indexes. Transfer to a healthy follower using its hexadecimal ID. Confirm the new leader, unchanged voters and a new committed value from a second endpoint.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `member`. Check version-specific flags with etcdctl or etcdutl help on the host.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Establish the current leader and voter health**

```bash
etcdctl --endpoints=127.0.0.1:16379 member list -w table
etcdctl --endpoints=127.0.0.1:16379 endpoint health --cluster
etcdctl --endpoints=127.0.0.1:16379 endpoint status --cluster -w table
etcdctl --endpoints=127.0.0.1:16379 get marker
```{{copy}}

Require three healthy members and one leader. Compare applied indexes and confirm the target is a caught-up voter. Copy the hexadecimal ID of a row with IS LEADER false and IS LEARNER false. Do not use an endpoint address as the ID.

**02   Transfer leadership and check a committed write**

```bash
etcdctl --endpoints=127.0.0.1:16379,127.0.0.1:16389,127.0.0.1:16399 \
  move-leader FOLLOWER_ID
etcdctl --endpoints=127.0.0.1:16379 endpoint status --cluster -w table
etcdctl --endpoints=127.0.0.1:16379 put handoff done
etcdctl --endpoints=127.0.0.1:16399 get handoff
etcdctl --endpoints=127.0.0.1:16389 get marker
```{{copy}}

Replace FOLLOWER_ID with the selected ID. Confirm the leader changed and the three member IDs stayed the same. The successful write and a linearizable read through another endpoint demonstrate working quorum. A three-voter store still needs two voters to commit.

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

Terminal help: `startexam help T29`

## X10b · High availability under partial failure

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

B   A three-voter etcd cluster also has one learner. One voter is unavailable. Is it safe to restart another healthy voter?

**Question**

Is another voter restart safe? Give yes/no and the required number of available voters

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X10b.answer`

Select **Check** after solving. For details run `verifyexam X10b`. Read the prompt again with `cat ~/X10b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Load-balancer backend count and etcd voter count can differ. Check the actual topology, especially with external etcd.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Count voting members and exclude learners. A majority of the configured voters must agree to commit. Prove a write and retain a backup before considering a membership change.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `member`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X10b.answer`

```plain
no 2
```{{copy}}

**Answer B   Count voting members**

```bash
etcdctl member list -w table
etcdctl endpoint status --cluster -w table
etcdctl endpoint health --cluster
```{{copy}}

Use the ETCDCTL settings in T4 on a healthy member. Three voters require two votes. A learner cannot supply the missing vote. Defer the restart and restore redundancy first.

Voters · Minimum votes required  

2 · 2. No failed voter can be tolerated.  

3 · 2. One failed voter can be tolerated.  

4 · 3. Still only one failed voter can be tolerated.  

5 · 3. Two failures can be tolerated.  

Load-balancer backend count and etcd voter count can differ. Check the actual topology, especially with external etcd.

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

Terminal help: `startexam help X10b`

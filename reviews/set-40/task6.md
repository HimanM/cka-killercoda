## T13 · Choose repair, replacement or restore

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Three etcd members exist. One disk has failed. The other two can commit proposals. A colleague suggests restoring yesterday’s snapshot to all members. What should happen first?

**Question**

Can the two live members still commit? Give yes/no and required quorum size

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T13.answer`

Select **Check** after solving. For details run `verifyexam T13`. Read the prompt again with `cat ~/T13.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A cluster of two voters needs both. Adding an unstarted voter at the wrong time can raise the majority requirement. Never issue membership changes based solely on a hostname guess.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Count voting members and exclude learners. A majority of the configured voters must agree to commit. Prove a write and retain a backup before considering a membership change.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `member`. Check version-specific flags with etcdctl or etcdutl help on the host.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T13.answer`

```plain
yes 2
```{{copy}}

**Determine whether the cluster can make progress**

Use the four ETCDCTL settings from T4 with a healthy endpoint. A learner does not vote. Compare voting membership with actual reachability.

```bash
etcdctl member list -w table
etcdctl endpoint status --cluster -w table
etcdctl endpoint health --cluster
etcdctl alarm list
```{{copy}}

Situation · Decision  

Two healthy voters of three · Quorum survives. Protect the current state with a fresh snapshot. Replace the failed member using the deployment’s supported procedure.  

One reachable out of three · Check for partitioned peers or a failed local route. One client’s view cannot prove a permanent loss of quorum.  

Two intact disks offline · Recover connectivity and the original members first. The recovered majority may have newer state than any backup.  

No recoverable majority · Fence the old cluster. Plan a coordinated restore from one verified snapshot into a new logical cluster.  

**Worked answer**

With two working voters, the current database can still record membership changes. Identify the failed member by ID and peer URL. Replace it one member at a time. For manually managed etcd, a new learner can catch up before promotion. For managed membership use that platform’s workflow.

Do not count a newly configured endpoint as a recovered voter. Confirm its sync progress, successful promotion if applicable and renewed health across the cluster. Recheck API readiness and application state.

A cluster of two voters needs both. Adding an unstarted voter at the wrong time can raise the majority requirement. Never issue membership changes based solely on a hostname guess.

</details>

Terminal help: `startexam help T13`

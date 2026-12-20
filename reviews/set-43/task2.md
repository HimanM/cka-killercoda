## T27 · Only the stopped member’s database survives

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The only available backup is a documented offline copy of member/snap/db from a stopped single-member lab. The operator has authorized a recovery rehearsal. The usual restore says the snapshot is missing its hash. Decide whether this file is usable.

**Question**

Restore flag required for an authorized raw backend copy with no appended integrity hash

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T27.answer`

Select **Check** after solving. For details run `verifyexam T27`. Read the prompt again with `cat ~/T27.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The isolated member started at revision 1000000214 and contained the expected marker key. The source checksum stayed unchanged. For a real switch use T6, then test content and writes with T22.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Distinguish a live snapshot from a copied backend. Inspect status first, then test recovery into a new directory. Only a successful restore and expected data prove the backup is usable.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `etcdutl`. Check version-specific flags with etcdctl or etcdutl help on the host.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T27.answer`

```plain
--skip-hash-check
```{{copy}}

**01   Identify the source before changing any option**

```bash
cd /root/offline
umask 077
etcdutl snapshot status db -w table
sha256sum db > db.sha256
etcdutl snapshot restore db --data-dir check
```{{copy}}

Use new paths. In the test, status printed revision 214 and a database hash. The restore still failed with snapshot missing hash. A raw backend file lacks the additional integrity hash attached by etcdctl snapshot save. The checksum just created tracks this copy from now on. It cannot authenticate the original.

**02   Choose the correct branch**

Evidence · Decision  

A normal snapshot fails · Stop. Check the trusted external checksum and retrieve another verified copy. Follow T20.  

The origin is unknown · Preserve all evidence. Establish how it was copied. No flag can make uncertain input trustworthy.  

Confirmed offline raw db · A last-resort restore may be possible. Committed updates still present only in the write-ahead log can be lost.  

**03   Rehearse away from all running members**

The following is a separate loopback-only exercise. Use a new directory. Substitute the real member details and TLS peer URL from T5 for a kubeadm recovery. Size the revision bump above the possible gap.

```bash
etcdutl snapshot restore db --data-dir trial --name cp1 \
  --initial-cluster cp1=http://127.0.0.1:30980 \
  --initial-advertise-peer-urls http://127.0.0.1:30980 \
  --initial-cluster-token trial8 --skip-hash-check \
  --bump-revision 1000000000 --mark-compacted
sha256sum -c db.sha256
```{{copy}}

The isolated member started at revision 1000000214 and contained the expected marker key. The source checksum stayed unchanged. For a real switch use T6, then test content and writes with T22.

</details>

Terminal help: `startexam help T27`

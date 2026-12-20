## T7 · What a successful restore looks like

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A recovered member answers health checks. How can you distinguish the original state, an empty member and the requested snapshot? Design a test with a known value before and after the backup.

**Question**

Choose the stronger proof of restored state, endpoint health or a pre-snapshot marker. Reply health or marker

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T7.answer`

Select **Check** after solving. For details run `verifyexam T7`. Read the prompt again with `cat ~/T7.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use a known Kubernetes object for a real cluster check. A new logical cluster can have different member and cluster IDs. Matching old IDs is the wrong test for success.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Record an original object UID and expected value. Restore to a fresh host directory and inspect the running mount after restart. A healthy API backed by the wrong database can still return objects with familiar names.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `restoring`. Check version-specific flags with etcdctl or etcdutl help on the host.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T7.answer`

```plain
marker
```{{copy}}

**Observed in a disposable etcd 3.6.5 lab**

The test used a standalone member on loopback with no Kubernetes data. These commands assume that isolated test member is already listening. Never write arbitrary keys into a Kubernetes backing store.

```bash
export ETCDCTL_ENDPOINTS=http://127.0.0.1:24790
etcdctl put /lab/marker blue
etcdctl snapshot save before.db
etcdutl snapshot status before.db -w table
etcdctl put /lab/marker green
etcdctl get /lab/marker
```{{copy}}

Stop the test process. Use an unused fresh directory and the original lab peer address. Restart the member with the restored directory and the same client and peer listeners.

```bash
etcdutl snapshot restore before.db --name cp1 --data-dir fresh \
  --initial-cluster cp1=http://127.0.0.1:24791 \
  --initial-advertise-peer-urls http://127.0.0.1:24791 \
  --bump-revision 1000000000 --mark-compacted
# After restart
etcdctl endpoint health
etcdctl get /lab/marker
etcdctl endpoint status -w json
```{{copy}}

Observed result · Interpretation  

green before stop · The live database had changed after the snapshot.  

blue after restore · The older value came back. An empty store would have returned no key.  

Revision 1000000002 · Snapshot revision 2 plus the requested bump gives this result.  

Use a known Kubernetes object for a real cluster check. A new logical cluster can have different member and cluster IDs. Matching old IDs is the wrong test for success.

</details>

Terminal help: `startexam help T7`

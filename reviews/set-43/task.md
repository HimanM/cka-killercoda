## T26 · Two identical names, two different objects

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The restored checkout namespace contains invoice with batch=may. A replacement created after the snapshot also carried that value. Prove that the original object returned. This exercise uses a fresh disposable cluster with one local member.

**Question**

Immutable metadata field that distinguishes the two objects

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T26.answer`

Select **Check** after solving. For details run `verifyexam T26`. Read the prompt again with `cat ~/T26.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

An empty diff with exit code 0 proves that the recorded UID returned. A UID survives ordinary edits. If the object was edited in place, use a changed field as in T22. Check fresh writes separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Record an original object UID and expected value. Restore to a fresh host directory and inspect the running mount after restart. A healthy API backed by the wrong database can still return objects with familiar names.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `restoring`. Check version-specific flags with etcdctl or etcdutl help on the host.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T26.answer`

```plain
metadata.uid
```{{copy}}

**01   Record a durable comparison outside the cluster**

Use T4 to verify TLS and the snapshot directory. In this independent drill invoice is a throwaway ConfigMap. Work as root on the lab server with a valid administrator kubeconfig. Choose unused paths.

```bash
cd /var/backups/cka
umask 077
kubectl -n checkout create cm invoice --from-literal=batch=may
kubectl -n checkout get cm invoice \
  -o jsonpath='{.metadata.uid}{"\n"}' > original.uid
etcdctl snapshot save identity.db
sha256sum identity.db > identity.sha256
etcdutl snapshot status identity.db -w table
```{{copy}}

**02   Simulate a replacement only in this drill**

```bash
kubectl -n checkout delete cm invoice
kubectl -n checkout create cm invoice --from-literal=batch=may
kubectl -n checkout get cm invoice \
  -o custom-columns=UID:.metadata.uid,BATCH:.data.batch
cat original.uid
```{{copy}}

The first UID began c0831acf in our test. Its replacement began 7ab98c0e. Both said may. Compare the full values on your cluster. Verify the checksum, then perform T5 and T6 with identity.db, the original member details and a fresh destination.

**03   After bringing back etcd and the API**

```bash
cd /var/backups/cka
kubectl get --raw=/readyz
kubectl -n checkout get cm invoice \
  -o jsonpath='{.metadata.uid}{"\n"}' > recovered.uid
diff -u original.uid recovered.uid
```{{copy}}

An empty diff with exit code 0 proves that the recorded UID returned. A UID survives ordinary edits. If the object was edited in place, use a changed field as in T22. Check fresh writes separately.

</details>

Terminal help: `startexam help T26`

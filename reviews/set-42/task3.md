## T22 · Prove a full Kubernetes restore

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Your lab has one local member, an authenticated etcd client, a fresh checkout namespace and authorization for a recovery rehearsal. Show that a snapshot restores an earlier object and that the recovered API accepts a new write.

**Question**

Name the object identity field to record before snapshot and after restore. Use dot notation

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T22.answer`

Select **Check** after solving. For details run `verifyexam T22`. Read the prompt again with `cat ~/T22.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The observed answers were ok, may and after. The marker proved which state returned. The new ConfigMap proved writes worked. Only create a verification object when the lab authorizes it.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Record an original object UID and expected value. Restore to a fresh host directory and inspect the running mount after restart. A healthy API backed by the wrong database can still return objects with familiar names.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `restoring`. Check version-specific flags with etcdctl or etcdutl help on the host.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T22.answer`

```plain
metadata.uid
```{{copy}}

**01   Establish two distinguishable states**

Use the same root session and the verified TLS environment from T4. Store the files on an approved protected filesystem. Use fresh file paths.

```bash
export KUBECONFIG=/etc/kubernetes/admin.conf
kubectl -n checkout create cm invoice --from-literal=batch=may
cd /var/backups/cka
umask 077
etcdctl snapshot save may.db
etcdutl snapshot status may.db -w table
sha256sum may.db > may.sha256
kubectl -n checkout patch cm invoice --type=merge \
  -p '{"data":{"batch":"june"}}'
kubectl -n checkout get cm invoice -o jsonpath='{.data.batch}{"\n"}'
```{{copy}}

Expect june. Protect the checksum separately. Use T5-T6 for a kubeadm lab, substituting may.db and may.sha256 and the actual member identity. Keep the old state available. On the isolated test host the API and etcd were independent processes.

**02   Measure before starting the API**

```bash
etcdctl endpoint health
etcdctl endpoint status -w json
```{{copy}}

The snapshot was at revision 212. Immediately after restart, before other writers connected, the member’s header revision was 1000000212. A later check can show a higher value. The revision does not give a wall-clock time.

**03   Start the API and verify read and write**

```bash
kubectl get --raw=/readyz
kubectl -n checkout get cm invoice -o jsonpath='{.data.batch}{"\n"}'
kubectl -n checkout create cm check --from-literal=note=after
kubectl -n checkout get cm check -o jsonpath='{.data.note}{"\n"}'
```{{copy}}

The observed answers were ok, may and after. The marker proved which state returned. The new ConfigMap proved writes worked. Only create a verification object when the lab authorizes it.

</details>

Terminal help: `startexam help T22`

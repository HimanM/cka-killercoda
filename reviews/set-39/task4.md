## T5 · Restore into a fresh directory

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

In an isolated single-member lab, recover the snapshot from T4 after confirmed data loss. Keep the original data directory. The member is cp1 and its peer URL is https://10.0.0.11:2380.

**Question**

Give the etcdutl restore flags that advance revision and invalidate stale watches

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T5.answer`

Select **Check** after solving. For details run `verifyexam T5`. Read the prompt again with `cat ~/T5.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Record an original object UID and expected value. Restore to a fresh host directory and inspect the running mount after restart. A healthy API backed by the wrong database can still return objects with familiar names.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `restoring`. Check version-specific flags with etcdctl or etcdutl help on the host.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T5.answer`

```plain
--bump-revision --mark-compacted
```{{copy}}

**1   Confirm the recovery boundary**

Single-member lab only. Use original PKI and compatible etcdutl. Preserve the latest state first. Keep T4’s root terminal open. Stop if /root/hold or /var/lib/etcd-restored already exists. With surviving quorum see T13.

```bash
cd /var/backups/cka
sha256sum -c before.sha256
etcdutl snapshot status before.db -w table
etcdutl snapshot restore --help | grep -E 'bump|compact'
grep -E 'name=|peer|data-dir' /etc/kubernetes/manifests/etcd.yaml
```{{copy}}

**2   Stop writers before storage**

```bash
mkdir -m 700 /root/hold
cd /etc/kubernetes/manifests
cp -a . /root/hold/original
mv kube-controller-manager.yaml kube-scheduler.yaml /root/hold/
mv kube-apiserver.yaml /root/hold/
crictl ps
```{{copy}}

Wait until all three have disappeared from the running list. Keep kubelet up. Move etcd out next and wait until crictl shows no running etcd before restoring.

```bash
mv /etc/kubernetes/manifests/etcd.yaml /root/hold/
crictl ps --name etcd
cd /var/backups/cka
```{{copy}}

**3   Rebuild the logical member offline**

```bash
test ! -e /var/lib/etcd-restored && \
etcdutl snapshot restore before.db --data-dir /var/lib/etcd-restored \
  --name cp1 --initial-cluster cp1=https://10.0.0.11:2380 \
  --initial-advertise-peer-urls https://10.0.0.11:2380 \
  --bump-revision 1000000000 --mark-compacted
```{{copy}}

Stop on any error. Use unused paths for /root/hold and /var/lib/etcd-restored. Confirm the peer URL and member name. Keep this terminal open for T6.

</details>

Terminal help: `startexam help T5`

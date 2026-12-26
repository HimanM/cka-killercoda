**Written checkpoint.** No cluster resources are provisioned.

In an isolated single-member lab, restore a previously saved `etcd` snapshot after confirmed data loss while keeping the original data directory intact.
- The member name is `controlplane` and its peer URL is `https://10.0.0.11:2380`.
- Identify the restore flags that advance the revision and invalidate stale watches.

### Question

Give the etcdutl restore flags that advance revision and invalidate stale watches

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/T5.answer`.

Select **Check** when finished.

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

Single-member lab only. Use original PKI and compatible etcdutl. Preserve the latest state first. Keep the root terminal open. Stop if /root/hold or /var/lib/etcd-restored already exists. If quorum survives, replace only the failed member instead of restoring all members.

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
  --name controlplane --initial-cluster controlplane=https://10.0.0.11:2380 \
  --initial-advertise-peer-urls https://10.0.0.11:2380 \
  --bump-revision 1000000000 --mark-compacted
```{{copy}}

Stop on any error. Use unused paths for /root/hold and /var/lib/etcd-restored. Confirm the peer URL and member name. Update the static Pod manifest mount next.

</details>

Terminal help: startexam help T5

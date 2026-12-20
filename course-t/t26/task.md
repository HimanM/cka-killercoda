## T26 · Two identical names, two different objects

Native two-node lab. Restore /var/backups/cka/before.db into a new directory with revision bump and compaction. Use the real controlplane peer URL. Keep /var/lib/etcd. Recover the original checkout/invoice with batch=may. Compare /root/cka-recovery/invoice.uid.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T26`. Read the prompt again with `cat ~/T26.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Keep both originals. Change only the hostPath once the old processes have stopped.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Record an original object UID and expected value. Restore to a fresh host directory and inspect the running mount after restart. A healthy API backed by the wrong database can still return objects with familiar names.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `restoring`. Check version-specific flags with etcdctl or etcdutl help on the host.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
cd /etc/kubernetes/manifests
grep -E -- '--name=|--initial-advertise-peer-urls=' etcd.yaml
mv kube-apiserver.yaml /root/cka-recovery/api.hold
mv etcd.yaml /root/cka-recovery/etcd.hold
crictl ps
```{{copy}}

Wait for both old containers to stop. Replace PEER_URL twice using the exact URL from grep.

```bash
etcdutl snapshot restore /var/backups/cka/before.db --name=controlplane --initial-cluster=controlplane=PEER_URL --initial-advertise-peer-urls=PEER_URL --bump-revision=1000000000 --mark-compacted --data-dir=/var/lib/etcd-restored
cd /root/cka-recovery
sed 's@path: /var/lib/etcd$@path: /var/lib/etcd-restored@' etcd.hold > etcd.new
diff -u etcd.hold etcd.new
```{{copy}}

Confirm that only the host path changed. Wait for etcd to run before copying api.hold.

```bash
cp etcd.new /etc/kubernetes/manifests/etcd.yaml
crictl ps --name etcd
cp api.hold /etc/kubernetes/manifests/kube-apiserver.yaml
kubectl get --raw=/readyz
cat /root/cka-recovery/invoice.uid
kubectl -n checkout get cm invoice -o yaml
```{{copy}}

Compare metadata.uid with the saved UID. The replacement had the same name and value.

The mirror Pod can show stale snapshot data. Use crictl ps --name etcd and inspect the current ID. The container path stays /var/lib/etcd. Its hostPath should be the restored directory.

```bash
crictl inspect CONTAINER_ID | grep -A 2 containerPath
```{{copy}}

**Follow the volume name from container to host**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
containers:
  - name: etcd
    volumeMounts:
      - name: etcd-data
        mountPath: /var/lib/etcd
volumes:
  - name: etcd-data
    hostPath:
      path: /var/lib/etcd-restored
```

</details>

Terminal help: `startexam help T26`

An earlier `etcd` snapshot is already restored in `/var/lib/etcd-may`. Switch the static `etcd` Pod to use `/var/lib/etcd-may` (keeping `/var/lib/etcd` intact) and recover ConfigMap `invoice` with `batch=may` in namespace `checkout`.

Keep both `/var/lib/etcd` and `/var/lib/etcd-may` on disk, and update only the `hostPath` in the static `etcd` manifest.

Select **Check** when finished.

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

Wait for both old containers to stop.

```bash
cd /root/cka-recovery
sed 's@path: /var/lib/etcd$@path: /var/lib/etcd-may@' etcd.hold > etcd.new
diff -u etcd.hold etcd.new
```{{copy}}

Confirm that only the host path changed. Wait for etcd to run before copying api.hold.

```bash
cp etcd.new /etc/kubernetes/manifests/etcd.yaml
crictl ps --name etcd
cp api.hold /etc/kubernetes/manifests/kube-apiserver.yaml
kubectl get --raw=/readyz
kubectl -n checkout get cm invoice -o yaml
```{{copy}}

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

Terminal help: startexam help T21

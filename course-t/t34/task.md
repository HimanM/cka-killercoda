On `controlplane`, restore the original `kubelet` configuration and service (preserved files are in `~/cka-recovery`) while keeping the API server and `etcd` containers running:
- Save a live `etcd` snapshot to `/var/backups/cka/direct.db` with a SHA-256 checksum sidecar at `/var/backups/cka/direct.db.sha256`.
- Perform an offline restore of `/var/backups/cka/direct.db` into `/var/backups/cka/trial`.
- Capture both stdout and stderr of the snapshot save command in `~/save.log` and of the restore command in `~/restore.log`.

Do not overwrite `/var/lib/etcd` or point the static `etcd` Pod at `/var/backups/cka/trial`.

Select **Check** when finished.

<details><summary>Tip</summary>

Use a fresh hosted lab. A kubelet failure need not stop existing static containers. Keep the running database untouched.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the service journal before touching the data plane. A failed client CA read points to a local configuration error. A separate restore directory tests snapshot usability.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters for kubernetes**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `snapshot save`. Check version-specific flags with etcdctl or etcdutl help on the host.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Compare with the protected original**

```bash
systemctl status kubelet --no-pager
journalctl -u kubelet -n 30 --no-pager
diff -u ~/cka-recovery/config.yaml /var/lib/kubelet/config.yaml
ls -l /etc/kubernetes/pki/ca.crt
cp ~/cka-recovery/config.yaml /var/lib/kubelet/config.yaml
systemctl restart kubelet
kubectl wait node/controlplane --for=condition=Ready --timeout=120s
kubectl get --raw=/readyz
```{{copy}}

Confirm the incorrect clientCAFile path in the diff before restoring the known-good file. Restarting kubelet reconciles existing static Pods. Replacing etcd or reinitializing the host would risk the live data.

**02   Inspect the endpoint and local certificate paths**

```bash
grep -E 'listen-client-urls|trusted-ca-file|cert-file|key-file' \
  /etc/kubernetes/manifests/etcd.yaml
ls /etc/kubernetes/pki/etcd
```{{copy}}

Use a client certificate trusted by the member. The peer endpoint on 2380 carries member traffic. The local client endpoint uses 2379.

**03   Save the database and capture diagnostics**

```bash
cd /var/backups/cka
etcdctl --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/healthcheck-client.crt \
  --key=/etc/kubernetes/pki/etcd/healthcheck-client.key \
  snapshot save direct.db > ~/save.log 2>&1
cat ~/save.log
etcdutl snapshot status direct.db -w table
sha256sum direct.db > direct.db.sha256
sha256sum -c direct.db.sha256
```{{copy}}

Redirect standard output first, then send diagnostics to that descriptor. Confirm the snapshot revision and successful checksum before restoring. A checksum detects subsequent file changes. The restore also verifies the snapshot’s internal integrity.

**04   Restore a separate offline copy**

```bash
etcdutl snapshot restore direct.db --data-dir=trial \
  > ~/restore.log 2>&1
cat ~/restore.log
ls trial/member/wal
etcdutl snapshot status trial/member/snap/db -w table
kubectl get --raw=/readyz
```{{copy}}

The trial member must contain the original marker and match the saved revision. This is an offline test. Do not redirect the static Pod to trial or overwrite /var/lib/etcd.

**Expected trust path**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
authentication:
  x509:
    clientCAFile: /etc/kubernetes/pki/ca.crt
```

</details>

Terminal help: startexam help T34

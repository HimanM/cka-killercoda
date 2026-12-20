## T23 · Take a snapshot with explicit flags

Native two-node lab. Work on controlplane. Save direct.db under /var/backups/cka with a sha256sum sidecar ending in .sha256. Keep the API and etcd running. Restore an offline copy into test or trial there.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T23`. Read the prompt again with `cat ~/T23.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the healthcheck client on 2379. A raw backend copy lacks the live snapshot checksum.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Verify that the chosen endpoint can serve a read before saving. Snapshot status reports revision and key count. Record a separate checksum so a later transfer can be checked without touching production data.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `snapshot save`. Confirm version-specific flags with etcdctl or etcdutl help on the lab host.

**Worked solution**

```bash
umask 077
cd /etc/kubernetes/pki/etcd
unset ETCDCTL_ENDPOINTS ETCDCTL_CACERT ETCDCTL_CERT ETCDCTL_KEY
etcdctl --endpoints=https://127.0.0.1:2379 --cacert=ca.crt --cert=healthcheck-client.crt --key=healthcheck-client.key snapshot save /var/backups/cka/direct.db
cd /var/backups/cka
etcdutl snapshot status direct.db -w table
sha256sum direct.db > direct.db.sha256
sha256sum -c direct.db.sha256
etcdutl snapshot restore direct.db --data-dir=test
etcdutl snapshot status test/member/snap/db -w table
```{{copy}}

Check verifies the live snapshot footer, the marker from this session, the checksum and unchanged API and etcd container IDs.

</details>

Terminal help: `startexam help T23`

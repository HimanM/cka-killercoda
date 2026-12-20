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

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `snapshot save`. Check version-specific flags with etcdctl or etcdutl help on the host.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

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

**Distinguish the client listener from the peer listener**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
command:
  - etcd
  - --name=cp1
  - --listen-client-urls=https://127.0.0.1:2379
  - --listen-peer-urls=https://10.0.0.11:2380
```

</details>

Terminal help: `startexam help T23`

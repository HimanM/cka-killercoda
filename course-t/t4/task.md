## T4 · Make a verifiable etcd backup

Native two-node lab. Work on controlplane. Save before.db under /var/backups/cka with a sha256sum sidecar ending in .sha256. Keep the API and etcd running.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T4`. Read the prompt again with `cat ~/T4.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the healthcheck client on 2379. A raw backend copy lacks the live snapshot checksum.

</details>

<details><summary>Solution and commands</summary>

```bash
umask 077
cd /etc/kubernetes/pki/etcd
unset ETCDCTL_ENDPOINTS ETCDCTL_CACERT ETCDCTL_CERT ETCDCTL_KEY
etcdctl --endpoints=https://127.0.0.1:2379 --cacert=ca.crt --cert=healthcheck-client.crt --key=healthcheck-client.key snapshot save /var/backups/cka/before.db
cd /var/backups/cka
etcdutl snapshot status before.db -w table
sha256sum before.db > before.db.sha256
sha256sum -c before.db.sha256
```{{copy}}

Check verifies the live snapshot footer, the marker from this session, the checksum and unchanged API and etcd container IDs.

</details>

Terminal help: `startexam help T4`

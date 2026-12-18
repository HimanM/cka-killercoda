## T23 · Take a snapshot with explicit flags

Save /var/backups/cka/direct.db from the local TLS endpoint. Do not stop the API server. A previous command reported “conflicting environment variable”. Finish with a checksum and an offline restore test in a new directory.

Inside exam-control-plane, use the local etcd client and kubeadm PKI. Write the requested snapshot and a matching sha256sum file by appending .sha256 to its name. For T23 restore offline into /var/backups/cka/test. Do not restart the API. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam T23`. Read the prompt again with `cat ~/T23.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Check the client port, CA and healthcheck client identity.

</details>

<details><summary>Solution and commands</summary>

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
docker exec -it exam-control-plane bash
cd /etc/kubernetes/pki/etcd
etcdctl --endpoints=https://127.0.0.1:2379 --cacert=ca.crt --cert=healthcheck-client.crt --key=healthcheck-client.key snapshot save /var/backups/cka/direct.db
sha256sum /var/backups/cka/direct.db > /var/backups/cka/direct.db.sha256
etcdutl snapshot status /var/backups/cka/direct.db -w table
etcdutl snapshot restore /var/backups/cka/direct.db --data-dir=/var/backups/cka/test
exit
```{{copy}}

</details>

Terminal help: `startexam help T23`

## T4 · Make a verifiable etcd backup

On cp1, save a live snapshot at /var/backups/cka/before.db. Record a checksum and inspect the revision. The cluster has one local etcd member and uses kubeadm certificates.

Inside exam-control-plane, use the local etcd client and kubeadm PKI. Write the requested snapshot and a matching sha256sum file by appending .sha256 to its name. For T23 restore offline into /var/backups/cka/test. Do not restart the API. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam T4`. Read the prompt again with `cat ~/T4.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Check the client port, CA and healthcheck client identity.

</details>

<details><summary>Solution and commands</summary>

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
docker exec -it exam-control-plane bash
cd /etc/kubernetes/pki/etcd
etcdctl --endpoints=https://127.0.0.1:2379 --cacert=ca.crt --cert=healthcheck-client.crt --key=healthcheck-client.key snapshot save /var/backups/cka/before.db
sha256sum /var/backups/cka/before.db > /var/backups/cka/before.db.sha256
etcdutl snapshot status /var/backups/cka/before.db -w table
exit
```{{copy}}

</details>

Terminal help: `startexam help T4`

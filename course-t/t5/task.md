## T5 · Restore into a fresh directory

In an isolated single-member lab, recover the snapshot from T4 after confirmed data loss. Keep the original data directory. The member is cp1 and its peer URL is https://10.0.0.11:2380.

The local member is exam-control-plane. Inspect the actual peer URL in its manifest. Restore /var/backups/cka/before.db inside that node to a NEW directory. Point the static Pod hostPath there. Retain /var/lib/etcd and recover shop/release color=blue. Use revision bump and mark-compacted for the Kubernetes watch cache. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam T5`. Read the prompt again with `cat ~/T5.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Only inside the nested kind node, inspect the actual peer URL first.

</details>

<details><summary>Solution and commands</summary>

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
docker exec -it exam-control-plane bash
cd /etc/kubernetes/manifests
grep -E -- '--name=|--initial-advertise-peer-urls=' etcd.yaml
mv kube-apiserver.yaml /root/api.hold
mv etcd.yaml /root/etcd.hold
crictl ps
etcdutl snapshot restore /var/backups/cka/before.db --name=exam-control-plane --initial-cluster=exam-control-plane=PEER_URL --initial-advertise-peer-urls=PEER_URL --bump-revision=1000000000 --mark-compacted --data-dir=/var/lib/etcd-restored
sed 's@path: /var/lib/etcd$@path: /var/lib/etcd-restored@' /root/etcd.hold > /root/etcd.new
diff -u /root/etcd.hold /root/etcd.new
cp /root/etcd.new etcd.yaml
cp /root/api.hold kube-apiserver.yaml
exit
kubectl -n shop get cm release -o yaml
```{{copy}}

Replace PEER_URL twice. Wait for the old API server and etcd containers to stop before restore. The diff should change only the hostPath. Keep the old data directory.

</details>

Terminal help: `startexam help T5`

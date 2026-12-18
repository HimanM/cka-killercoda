## L9b · The API points at the wrong database

Repair 40   /   The control plane moved. The API still calls the previous external etcd address. Preserve all member data.

Restore API readiness on exam-control-plane. Inspect the static Pod and etcd listener. Keep the same data and original cluster identity. A known-good copy is in /root/api.original on the node. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs. The injected condition uses a local configuration or service failure. Trust the live evidence over the paper symptom.

Select **Check** after solving. For details run `verifyexam L9b`. Read the prompt again with `cat ~/L9b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect the latest stopped container and compare the known-good manifest.

</details>

<details><summary>Solution and commands</summary>

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
docker exec -it exam-control-plane bash
crictl ps -a --name kube-apiserver
cd /etc/kubernetes/manifests
grep -- --listen-client-urls etcd.yaml
diff -u /root/api.original kube-apiserver.yaml
cp /root/api.original kube-apiserver.yaml
exit
kubectl get --raw=/readyz
```{{copy}}

If the manifest is missing the diff reports it. Inspect the original before copying. Wait for the kubelet to recreate the static Pod. Retry the readiness check until it returns ok. If it still fails, inspect the newest container logs.

</details>

Terminal help: `startexam help L9b`

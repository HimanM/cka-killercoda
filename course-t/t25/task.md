## T25 · The API replies while storage is down

A version request succeeds on cp1. Another administrator reports a failing API health check. Decide whether to edit the client configuration, restart the API server or investigate its storage connection. You have administrator access.

Native two-node Killercoda incident. Work as root on controlplane. Recover local etcd and full API readiness. Inspect /root/cka-recovery for displaced files. Preserve the original data, certificates and cka-proof/original. The API may stop answering even /version during a prolonged outage.

Select **Check** after solving. For details run `verifyexam T25`. Read the prompt again with `cat ~/T25.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare the static manifest directory with the running containers on controlplane. A failed API can hide its own mirror Pods.

</details>

<details><summary>Solution and commands</summary>

On controlplane, inspect the local processes and the API dependency.

```bash
kubectl --request-timeout=5s get --raw=/version
kubectl --request-timeout=9s get --raw='/readyz?verbose'
crictl ps -a --name etcd
crictl ps -a --name kube-apiserver
ls /etc/kubernetes/manifests
ls /root/cka-recovery
grep -- --data-dir /root/cka-recovery/etcd.yaml
```{{copy}}

The kubelet stopped watching the displaced manifest. The existing database is intact. Restore the file only if the destination is missing.

```bash
mv -n /root/cka-recovery/etcd.yaml /etc/kubernetes/manifests/
crictl ps --name etcd
```{{copy}}

Wait for the kubelet to recreate etcd. Give the API time to reconnect, then run these checks again if needed.

```bash
kubectl get --raw=/readyz/etcd
kubectl get --raw=/readyz
kubectl -n cka-proof get cm original -o yaml
kubectl get nodes
```{{copy}}

Both readiness probes must return ok. The original ConfigMap must still hold state=before. Do not run kubeadm reset or recreate the database.

</details>

Terminal help: `startexam help T25`

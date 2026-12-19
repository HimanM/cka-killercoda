## L9a · The API points at the wrong database

Native two-node lab. Use controlplane and the original kubeadm files in /root/cka-recovery. Restore the API without changing the data or CA. This is a fresh incident. A startup error can leave port 6443 closed.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam L9a`. Read the prompt again with `cat ~/L9a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use crictl while the API is unavailable. Compare the local manifest with the saved original.

</details>

<details><summary>Solution and commands</summary>

```bash
crictl ps -a --name kube-apiserver
cd /etc/kubernetes/manifests
ls /root/cka-recovery
grep -- --listen-client-urls etcd.yaml
diff -u /root/cka-recovery/kube-apiserver.yaml kube-apiserver.yaml
cp /root/cka-recovery/kube-apiserver.yaml kube-apiserver.yaml
kubectl --request-timeout=8s get --raw=/readyz
kubectl -n cka-proof get cm original
```{{copy}}

A missing file also explains a failed diff. Restore only the known-good API manifest. Allow the static Pod to restart. Keep backup copies outside the watched directory.

</details>

Terminal help: `startexam help L9a`

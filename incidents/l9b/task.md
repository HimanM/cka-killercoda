## L9b · The API points at the wrong database

Native two-node lab. Use controlplane and the original kubeadm files in /root/cka-recovery. Restore the API without changing the data or CA. This is a fresh incident. A startup error can leave port 6443 closed.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam L9b`. Read the prompt again with `cat ~/L9b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use crictl while the API is unavailable. Compare the local manifest with the saved original.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

When the API is unavailable, inspect local containers including exited attempts. Read the newest failed API log and compare the named endpoint or file with the static manifest. A missing container points earlier to kubelet or the manifest directory.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **crictl**. Choose [Debugging Kubernetes nodes with crictl](https://kubernetes.io/docs/tasks/debug/debug-cluster/crictl/), then use Ctrl+F for `crictl logs`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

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

**Match the API client endpoint and etcd trust files**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
command:
  - kube-apiserver
  - --etcd-servers=https://127.0.0.1:2379
  - --etcd-cafile=/etc/kubernetes/pki/etcd/ca.crt
  - --etcd-certfile=/etc/kubernetes/pki/apiserver-etcd-client.crt
  - --etcd-keyfile=/etc/kubernetes/pki/apiserver-etcd-client.key
```

</details>

Terminal help: `startexam help L9b`

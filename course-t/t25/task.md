## T25 · The API replies while storage is down

Native two-node lab. Work on controlplane. Recover full API readiness. Inspect /root/cka-recovery and preserve the original data, PKI and cka-proof/original. The API can stop answering during a prolonged outage.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T25`. Read the prompt again with `cat ~/T25.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare the static manifest directory with the running containers on controlplane. A failed API can hide its own mirror Pods.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare a version reply with verbose readiness. The former proves a listener answered. A storage failure on readyz directs the investigation to local etcd, its manifest and the original data path.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **cluster troubleshooting**. Choose [Troubleshooting Clusters](https://kubernetes.io/docs/tasks/debug/debug-cluster/), then use Ctrl+F for `control plane nodes`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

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

Wait for etcd to appear in crictl ps. Reconciliation can take a minute. Repeat readiness checks before querying objects.

```bash
kubectl --request-timeout=9s get --raw=/readyz/etcd
kubectl --request-timeout=9s get --raw=/readyz
kubectl -n cka-proof get cm original -o yaml
kubectl get nodes
```{{copy}}

Both readiness probes must return ok. The original ConfigMap must still hold state=before. Do not run kubeadm reset or recreate the database.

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

Terminal help: `startexam help T25`

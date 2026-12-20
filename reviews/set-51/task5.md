## m1 · Timed case 01

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The API is unavailable. Its last container log names a refused localhost port. The etcd manifest lists the client on 2379. Correct only the cause and leave evidence that the API is ready.

Evidence exercise only. Write your plan on this playground. Do not run host or storage changes here.
Offline evidence or prepared cp1. Never introduce a fault on a working cluster. The API Pod stopped with a connection refusal on 127.0.0.1:2399. Its manifest contains --etcd-servers=https://127.0.0.1:2399. The local member listens on https://127.0.0.1:2379 and a TLS-authenticated endpoint health check succeeds. Write the minimal edit, backup location and readiness check.

**Question**

Give the complete corrected datastore flag and the readiness endpoint

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/m1.answer`

Select **Check** after solving. For details run `verifyexam m1`. Read the prompt again with `cat ~/m1.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

When the API is unavailable, inspect local containers including exited attempts. Read the newest failed API log and compare the named endpoint or file with the static manifest. A missing container points earlier to kubelet or the manifest directory.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **crictl**. Choose [Debugging Kubernetes nodes with crictl](https://kubernetes.io/docs/tasks/debug/debug-cluster/crictl/), then use Ctrl+F for `crictl logs`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/m1.answer`

```plain
--etcd-servers=https://127.0.0.1:2379 /readyz
```{{copy}}

**01   Correct the failing connection**

Run as root on cp1. Replace CONTAINER_ID with the failed API server ID. Check the client listener and health before changing the file.

```bash
crictl ps -a --name kube-apiserver
crictl logs CONTAINER_ID 2>&1 | tail -25
grep -- '--etcd-servers' /etc/kubernetes/manifests/kube-apiserver.yaml
grep -- '--listen-client-urls' /etc/kubernetes/manifests/etcd.yaml
export ETCDCTL_ENDPOINTS=https://127.0.0.1:2379
export ETCDCTL_CACERT=/etc/kubernetes/pki/etcd/ca.crt
export ETCDCTL_CERT=/etc/kubernetes/pki/etcd/healthcheck-client.crt
export ETCDCTL_KEY=/etc/kubernetes/pki/etcd/healthcheck-client.key
etcdctl endpoint health
```{{copy}}

For the stated fault replace the incorrect flag with --etcd-servers=https://127.0.0.1:2379. Keep the leading YAML list dash. Preserve the exact original elsewhere.

```bash
mkdir -m 700 /root/repair
cp -a /etc/kubernetes/manifests/kube-apiserver.yaml /root/repair/
vi /etc/kubernetes/manifests/kube-apiserver.yaml
diff -u /root/repair/kube-apiserver.yaml \
  /etc/kubernetes/manifests/kube-apiserver.yaml
crictl ps --name kube-apiserver
kubectl --kubeconfig=/etc/kubernetes/admin.conf get --raw=/readyz
```{{copy}}

</details>

Terminal help: `startexam help m1`

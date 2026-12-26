**Written checkpoint.** No cluster resources are provisioned.

The API server repeatedly exits on a single `kubeadm` control-plane node, and its latest log reports a refused connection to `127.0.0.1` on port `2378`.
- Identify the configuration fix needed to restore API access without rebuilding the cluster.

### Question

Confirmed client listener is 2379. Give the corrected complete API server flag

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/T2.answer`.

Select **Check** when finished.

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

Save this line in `~/T2.answer`

```plain
--etcd-servers=https://127.0.0.1:2379
```{{copy}}

**Read the stopped container**

```bash
sudo -i
systemctl is-active kubelet containerd
crictl ps -a --name kube-apiserver
crictl logs CONTAINER_ID 2>&1 | tail -45
grep -- --etcd- /etc/kubernetes/manifests/kube-apiserver.yaml
grep -- --listen- /etc/kubernetes/manifests/etcd.yaml
ss -lntp | grep 2379
```{{copy}}

Replace CONTAINER_ID with the latest failed API container ID. The local etcd client listens at https://127.0.0.1:2379. Verify etcd endpoint health separately. Port 2380 is for peers.

**Change the single wrong flag**

```bash
mkdir -m 700 /root/api-repair
cp -a /etc/kubernetes/manifests/kube-apiserver.yaml /root/api-repair/original
cp -a /root/api-repair/original /root/api-repair/fixed
vi /root/api-repair/fixed
diff -u /root/api-repair/original /root/api-repair/fixed
```{{copy}}

The edited line must read - --etcd-servers=https://127.0.0.1:2379 at its original indentation. A diff exit code of 1 means the files differ. Review the change, then replace the watched file.

```bash
cp -a /root/api-repair/fixed /etc/kubernetes/manifests/kube-apiserver.yaml
crictl ps --name kube-apiserver
kubectl --kubeconfig=/etc/kubernetes/admin.conf get --raw=/readyz
```{{copy}}

Wait for kubelet to reconcile. If a new error appears, read the newest container log. Never leave backup copies in the watched directory. Kubelet can parse a file even when its extension is .bak.

</details>

Terminal help: startexam help T2

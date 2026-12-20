## T2 · Repair a crashing API server

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The API server repeatedly exits on a single kubeadm control plane. Its last log reports a refused connection to 127.0.0.1:2378. Restore access without rebuilding the cluster.

**Question**

Confirmed client listener is 2379. Give the corrected complete API server flag

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T2.answer`

Select **Check** after solving. For details run `verifyexam T2`. Read the prompt again with `cat ~/T2.txt`. Verify runtime behavior separately.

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

Replace CONTAINER_ID with the latest failed API container ID. The local etcd client listens at https://127.0.0.1:2379. Verify health with T4. Port 2380 is for peers.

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

Terminal help: `startexam help T2`

**Written checkpoint.** No cluster resources are provisioned.

Local port `6443` refuses connections and the API server container exits with an unknown flag. A known-good copy of the manifest exists in `/root/known`. Prove which line changed and repair only that line.

### Question

Local runtime command to list all containers and the readiness path after repair

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/X2a.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

2380 is normally peer traffic. A healthy store behind a wrong URL needs a client correction. Restoring an older database would lose writes.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

When the API is unavailable, inspect local containers including exited attempts. Read the newest failed API log and compare the named endpoint or file with the static manifest. A missing container points earlier to kubelet or the manifest directory.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **crictl**. Choose [Debugging Kubernetes nodes with crictl](https://kubernetes.io/docs/tasks/debug/debug-cluster/crictl/), then use Ctrl+F for `crictl logs`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X2a.answer`

```plain
crictl ps -a /readyz
```{{copy}}

**Recover the process**

```bash
sudo -i
crictl ps -a --name kube-apiserver
diff -u /root/known/kube-apiserver.yaml \
  /etc/kubernetes/manifests/kube-apiserver.yaml
mkdir -m 700 /root/api
cp -a /etc/kubernetes/manifests/kube-apiserver.yaml /root/api/before
cp -a /etc/kubernetes/manifests/kube-apiserver.yaml /root/api/new
vi /root/api/new
diff -u /etc/kubernetes/manifests/kube-apiserver.yaml /root/api/new
```{{copy}}

Read crictl logs for the exited ID. After confirming only the invalid flag changed, place the revised file at the original path. Monitor the container and check readiness.

```bash
cp -a /root/api/new /etc/kubernetes/manifests/kube-apiserver.yaml
crictl ps --name kube-apiserver
export KUBECONFIG=/etc/kubernetes/admin.conf
kubectl get --raw='/readyz?verbose'
```{{copy}}

</details>

Terminal help: startexam help X2a

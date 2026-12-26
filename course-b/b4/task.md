On cluster context `kind-exam` (environment file `~/fault/env`), the API server exits after a manifest edit on `exam-control-plane`. Recover API readiness while preserving the original etcd data and PKI; a known-good copy of the manifest is at `/root/api.original` inside `exam-control-plane`.

This single-node `kind` cluster runs only `exam-control-plane` in context `kind-exam` (environment file `~/fault/env`). Inspect the static Pod manifest and local etcd listener inside `exam-control-plane`, and keep the existing data and cluster identity.

Select **Check** when finished.

<details><summary>Tip</summary>

Inspect the latest stopped container and compare the known-good manifest.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

When the API is unavailable, inspect local containers including exited attempts. Read the newest failed API log and compare the named endpoint or file with the static manifest. A missing container points earlier to kubelet or the manifest directory.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **crictl**. Choose [Debugging Kubernetes nodes with crictl](https://kubernetes.io/docs/tasks/debug/debug-cluster/crictl/), then use Ctrl+F for `crictl logs`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Only in the dedicated lab. Source `~/fault/env` and confirm context `kind-exam` first.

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

**Find the kubelet’s watched directory**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
staticPodPath: /etc/kubernetes/manifests
```

</details>

Terminal help: startexam help B4

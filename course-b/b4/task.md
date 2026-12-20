## B4 · Repair the API with kubectl offline

The API process exits after a manifest edit. Recover access in the isolated exam cluster. Preserve the original etcd data and PKI. A copy of the correct manifest is available inside the training node.

Restore API readiness on exam-control-plane. Inspect the static Pod and etcd listener. Keep the same data and original cluster identity. A known-good copy is in /root/api.original on the node. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam B4`. Read the prompt again with `cat ~/B4.txt`. Verify runtime behavior separately.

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

**Find the kubelet’s watched directory**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
staticPodPath: /etc/kubernetes/manifests
```

</details>

Terminal help: `startexam help B4`

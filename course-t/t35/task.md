The API server on `controlplane` became unhealthy after a manifest edit:
- Restore the original probe configuration and API server readiness.
- Keep existing `etcd` data, certificates, and the API endpoint intact (preserved manifests are in `~/cka-recovery`).

Inspect `kubelet` logs and container status on `controlplane` before updating `/etc/kubernetes/manifests/kube-apiserver.yaml`.

Select **Check** when finished.

<details><summary>Tip</summary>

When API requests fail, inspect kubelet and CRI output from the host. A listening socket alone does not establish readiness.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Static Pod probes are executed by kubelet. A mismatch between their ports and the API listener can make a running process look unavailable.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **create static pods**. Choose [Create static Pods](https://kubernetes.io/docs/tasks/configure-pod-container/static-pod/), then use Ctrl+F for `kubelet`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Trace the failing port**

```bash
crictl ps -a --name kube-apiserver
journalctl -u kubelet -n 80 --no-pager
ss -lnt | grep 6443
cd /etc/kubernetes/manifests
grep -nE 'secure-port|[pP]ort:|probe-port|Probe:' kube-apiserver.yaml
diff -u ~/cka-recovery/kube-apiserver.yaml kube-apiserver.yaml
```{{copy}}

The listener uses 6443 but the probes target 6433. In the backup, port may be 6443 or the name probe-port. Match that name to containerPort 6443. Keep backups outside the manifest directory so kubelet cannot load a second copy.

**02   Restore only the expected configuration**

```bash
cp ~/cka-recovery/kube-apiserver.yaml ~/api.fixed
mv ~/api.fixed /etc/kubernetes/manifests/kube-apiserver.yaml
crictl ps --name kube-apiserver
kubectl get --raw='/readyz?verbose'
kubectl -n kube-system get pod kube-apiserver-controlplane
```{{copy}}

Give kubelet time to reread the file. Retry the last two checks after the container starts. Require a successful readyz result and a Ready mirror Pod. Deleting the mirror would leave the faulty source unchanged.

**Numeric readiness target**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
readinessProbe:
  httpGet:
    path: /readyz
    port: 6443
    scheme: HTTPS
```

</details>

Terminal help: startexam help T35

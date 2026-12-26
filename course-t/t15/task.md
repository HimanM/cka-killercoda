Worker `node01` stopped reporting as `Ready`. Connect to `node01` via SSH and restore the worker to `Ready` with a renewing `Lease` so Pod `waiting` in namespace `cka-proof` starts running (a displaced client certificate symlink is under `/root` on `node01`, and its target remains valid). Keep the existing worker registration and data intact.

Inspect the `kubelet` logs and PKI files under `/var/lib/kubelet/pki` and `/root` on `node01` before making changes.

Select **Check** when finished.

<details><summary>Tip</summary>

Check the lease and inspect both worker services before choosing one.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the kubelet client certificate dates and identity before examining pending requests. Approve only a verified node identity and confirm a new heartbeat after the kubelet reconnects.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubelet certificate rotation**. Choose [Configure Certificate Rotation for the Kubelet](https://kubernetes.io/docs/tasks/tls/certificate-rotation/), then use Ctrl+F for `rotation`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl get nodes
kubectl -n kube-node-lease get lease node01 -o yaml
ssh node01
systemctl is-active kubelet containerd
journalctl -u kubelet -n 12 --no-pager
ls -l /root/cka-client-link
cd /var/lib/kubelet/pki
mv -n /root/cka-client-link kubelet-client-current.pem
systemctl restart kubelet
exit
kubectl wait node/node01 --for=condition=Ready --timeout=120s
kubectl -n kube-node-lease get lease node01 -o yaml
kubectl -n cka-proof get pod waiting -o wide
```{{copy}}

Compare renewTime before and after. A cached Ready condition alone is weak evidence. Allow the worker time to pull the test image.

**Check kubelet client rotation**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
rotateCertificates: true
```

</details>

Terminal help: startexam help T15

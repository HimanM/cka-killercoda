## L11b · Access denied and kubelet identity

Native two-node lab. Worker w2 is node01. Use ssh node01. Restore the original worker, a renewing lease and cka-proof/waiting. The broken rotation is modeled by a displaced client symlink in /root. Its target is still valid.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam L11b`. Read the prompt again with `cat ~/L11b.txt`. Verify runtime behavior separately.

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

Terminal help: `startexam help L11b`

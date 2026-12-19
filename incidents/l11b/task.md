## L11b · Access denied and kubelet identity

Native two-node lab. Worker w2 is node01. Use ssh node01. Restore the original worker, a renewing lease and cka-proof/waiting. The broken rotation is modeled by a displaced client symlink in /root. Its target is still valid.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam L11b`. Read the prompt again with `cat ~/L11b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Check the lease and inspect both worker services before choosing one.

</details>

<details><summary>Solution and commands</summary>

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

</details>

Terminal help: `startexam help L11b`

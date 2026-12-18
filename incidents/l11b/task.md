## L11b · Access denied and kubelet identity

Repair 28   /   The worker reports Unauthorized after certificate rotation. Request access works for an administrator.

The worker has a bad kubelet client configuration. Restore the original kubelet.conf from /root on exam-worker. Keep the existing node identity and verify the worker lease. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs. The injected condition uses a local configuration or service failure. Trust the live evidence over the paper symptom.

Select **Check** after solving. For details run `verifyexam L11b`. Read the prompt again with `cat ~/L11b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect kubelet service logs and compare its original client configuration.

</details>

<details><summary>Solution and commands</summary>

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
docker exec -it exam-worker bash
cp /root/kubelet.conf /etc/kubernetes/kubelet.conf
systemctl restart kubelet
exit
kubectl get nodes
```{{copy}}

</details>

Terminal help: `startexam help L11b`

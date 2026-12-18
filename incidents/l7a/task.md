## L7a · Read the host before changing the node

Repair 11   /   A worker stops updating its lease after a reboot. The runtime is active but kubelet is failed.

Recover the worker exam-worker without resetting it. Confirm its lease advances and drill/waiting starts there. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs. The injected condition uses a local configuration or service failure. Trust the live evidence over the paper symptom.

Select **Check** after solving. For details run `verifyexam L7a`. Read the prompt again with `cat ~/L7a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare kubelet and containerd service state.

</details>

<details><summary>Solution and commands</summary>

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
docker exec -it exam-worker bash
systemctl status kubelet --no-pager
systemctl start kubelet
exit
kubectl get nodes
```{{copy}}

</details>

Terminal help: `startexam help L7a`

## L7b · Read the host before changing the node

Repair 33   /   Kubelet logs a CRI connection failure. crictl without a specified endpoint also fails.

Restore kubelet connectivity to containerd on exam-worker. Preserve runtime state. Confirm a new Pod runs on the worker. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs. This variant stops containerd. Inspect service enablement before modifying any endpoint.

Select **Check** after solving. For details run `verifyexam L7b`. Read the prompt again with `cat ~/L7b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Check runtime state and endpoint.

</details>

<details><summary>Solution and commands</summary>

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
docker exec -it exam-worker bash
systemctl enable --now containerd
crictl info
exit
kubectl get nodes
```{{copy}}

</details>

Terminal help: `startexam help L7b`

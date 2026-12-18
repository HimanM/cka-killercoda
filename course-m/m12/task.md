## m12 · Timed case 12

The kubelet cannot contact the configured containerd endpoint after boot. The service is disabled. Restore the intended service and verify node readiness from the administration host.

Restore kubelet connectivity to containerd on exam-worker. Preserve runtime state. Confirm a new Pod runs on the worker. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs. This variant stops containerd. Inspect service enablement before modifying any endpoint.

Select **Check** after solving. For details run `verifyexam m12`. Read the prompt again with `cat ~/m12.txt`. Verify runtime behavior separately.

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

Terminal help: `startexam help m12`

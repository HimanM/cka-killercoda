## T8 · Isolate a NotReady worker

Node w2 stopped reporting after a reboot. Other nodes are Ready. Determine whether the problem is a stopped kubelet, a dead runtime or networking. Recover w2 without resetting it.

Recover the worker exam-worker without resetting it. Confirm its lease advances and drill/waiting starts there. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam T8`. Read the prompt again with `cat ~/T8.txt`. Verify runtime behavior separately.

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

Terminal help: `startexam help T8`

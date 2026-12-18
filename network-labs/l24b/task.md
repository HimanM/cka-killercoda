## L24b · No network after bootstrap

Network 02   /   One worker fails CNI ADD with “failed to find plugin bridge”. Other workers are healthy.

Recover CNI ADD on exam-worker. A misplaced plugin is under /root on that node. Recover drill/waiting without deleting the cluster. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam L24b`. Read the prompt again with `cat ~/L24b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Read sandbox errors before checking the worker plugin path.

</details>

<details><summary>Solution and commands</summary>

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
docker exec -it exam-worker bash
mv /root/bridge /opt/cni/bin/bridge
exit
kubectl -n drill get pods
```{{copy}}

</details>

Terminal help: `startexam help L24b`

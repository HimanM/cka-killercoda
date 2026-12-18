## J2 · A Pod has no IP address

After worker w2 was rebuilt, new Pods stay in ContainerCreating. Older Pods on w1 still serve requests. Events mention FailedCreatePodSandBox. Decide whether editing the Service can help.

Recover CNI ADD on exam-worker. A misplaced plugin is under /root on that node. Recover drill/waiting without deleting the cluster. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam J2`. Read the prompt again with `cat ~/J2.txt`. Verify runtime behavior separately.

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

Terminal help: `startexam help J2`

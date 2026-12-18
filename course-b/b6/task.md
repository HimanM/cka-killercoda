## B6 · Recover an absent scheduler

Existing Pods still serve requests. A new Pod has no assigned node and receives no scheduling decision. Restore the scheduler without assigning the Pod by hand.

Recover scheduling from the displaced manifest in /root on exam-control-plane. Allow drill/waiting to schedule normally. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam B6`. Read the prompt again with `cat ~/B6.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Check for a running scheduler and a manifest in the watched path.

</details>

<details><summary>Solution and commands</summary>

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
docker exec -it exam-control-plane bash
mv /root/kube-scheduler.yaml /etc/kubernetes/manifests/
exit
kubectl -n drill get pods -o wide
```{{copy}}

</details>

Terminal help: `startexam help B6`

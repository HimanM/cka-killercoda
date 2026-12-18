## L25a · IP pools and remote Pod paths

Network 03   /   Agents are Ready. One worker cannot allocate any more addresses, although its Node object still lists a Pod CIDR.

On exam-worker the host-local allocation range is artificially restricted. Repair /etc/cni/net.d/10-flannel.conflist using the original under /root and get drill/waiting online. Never clear existing leases. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam L25a`. Read the prompt again with `cat ~/L25a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare host-local allocation ranges with the worker Pod CIDR.

</details>

<details><summary>Solution and commands</summary>

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
docker exec -it exam-worker bash
cp /root/10-flannel.conflist /etc/cni/net.d/10-flannel.conflist
exit
kubectl -n drill get pods
```{{copy}}

</details>

Terminal help: `startexam help L25a`

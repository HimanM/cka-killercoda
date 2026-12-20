## L26b · A broken tunnel or an overlapping subnet

Network 19   /   Connecting a VPN diverts a Pod subnet. Traffic to that subnet fails, while another remote subnet works.

Inside exam-control-plane repair the accidental route to the worker backend Pod. Leave Flannel and both original Pods intact. Test from drill/local to the worker Pod IP on 80. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam L26b`. Read the prompt again with `cat ~/L26b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Check the route to the exact destination before changing the overlay.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare local and remote direct Pod traffic. A cross-node-only failure warrants checking the route to the remote Pod CIDR and its next hop. A more specific route can override the expected tunnel.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **services networking**. Choose [Services, Load Balancing, and Networking](https://kubernetes.io/docs/concepts/services-networking/), then use Ctrl+F for `Pod network`.

**Worked solution**

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
kubectl -n drill get pods -o wide
docker exec -it exam-control-plane bash
ip route show type blackhole
ip route del blackhole POD_IP/32
exit
```{{copy}}

Replace POD_IP with the address of remote.

</details>

Terminal help: `startexam help L26b`

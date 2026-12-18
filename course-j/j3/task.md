## J3 · Flannel fails between nodes

Requests to a local Pod work. The same server on w2 works from w2 but times out from w1. A second test succeeds for small responses and stalls for large ones. Investigate the two symptoms separately.

Inside exam-control-plane repair the accidental route to the worker backend Pod. Leave Flannel and both original Pods intact. Test from drill/local to the worker Pod IP on 80. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam J3`. Read the prompt again with `cat ~/J3.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Check the route to the exact destination before changing the overlay.

</details>

<details><summary>Solution and commands</summary>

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

Terminal help: `startexam help J3`

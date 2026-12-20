## L26a · A broken tunnel or an overlapping subnet

Network 05   /   Small replies work between nodes. Large transfers stall. Confirm whether the path can carry the interface MTU.

Adapted lab. Repair the interface MTU inside exam-worker. Use the underlay MTU minus 50 bytes for IPv4 VXLAN. Verify the corrected flannel.1 setting. This lab grades the interface, not an external WAN. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam L26a`. Read the prompt again with `cat ~/L26a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Subtract the VXLAN overhead from this node’s underlay MTU.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Keep source and destination fixed and vary payload size. Small replies with failing large transfers suggest a path MTU problem. Account for encapsulation overhead and repeat the larger transfer after repair.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **services networking**. Choose [Services, Load Balancing, and Networking](https://kubernetes.io/docs/concepts/services-networking/), then use Ctrl+F for `Pod network`.

**Worked solution**

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
docker exec -it exam-worker bash
cat /sys/class/net/eth0/mtu
ip link set flannel.1 mtu CORRECT_MTU
exit
```{{copy}}

Replace CORRECT_MTU with the printed value minus 50.

</details>

Terminal help: `startexam help L26a`

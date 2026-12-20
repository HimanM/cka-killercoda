## J3 · Flannel fails between nodes

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Requests to a local Pod work. The same server on w2 works from w2 but times out from w1. A second test succeeds for small responses and stalls for large ones. Investigate the two symptoms separately.

**Question**

Which interface parameter should you compare if only large transfers stall?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J3.answer`

Select **Check** after solving. For details run `verifyexam J3`. Read the prompt again with `cat ~/J3.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare local and remote direct Pod traffic. A cross-node-only failure warrants checking the route to the remote Pod CIDR and its next hop. A more specific route can override the expected tunnel.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **services networking**. Choose [Services, Load Balancing, and Networking](https://kubernetes.io/docs/concepts/services-networking/), then use Ctrl+F for `Pod network`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/J3.answer`

```plain
MTU
```{{copy}}

**01   Confirm the backend before assuming a port**

```bash
alias k=kubectl
k get pods -A -o wide | grep -i flannel
k -n kube-flannel get ds,cm
k -n kube-flannel get cm kube-flannel-cfg -o yaml
k get node w2 -o yaml | grep -E 'flannel|podCIDR'
```{{copy}}

Substitute the discovered namespace and names. In a Kubernetes subnet-manager installation compare the cluster network, node subnet, advertised IP and actual route to the peer. On both affected hosts, run the following with the remote addresses.

```bash
ip -br address
ip route get 10.244.2.8
ip route get 10.0.0.12
ip -d link show type vxlan
sudo cat /run/flannel/subnet.env
```{{copy}}

Actual backend · Worked diagnosis  

Linux VXLAN · If the route points into the tunnel but peer traffic is blocked, verify its configured UDP port. The Linux default is 8472. Restore the intended node-to-node rule only.  

host-gw · The next hop should be the remote node’s address. Verify direct layer-2 reachability. Opening a VXLAN port cannot repair this mode.  

Several host interfaces · If both nodes advertise the wrong interface, compare the agent’s interface setting with the unique routable node IPs. Correct the deployment configuration.  

**02   Only large responses stall**

Compare underlay MTU, tunnel MTU, FLANNEL_MTU and the Pod interface. Investigate path MTU discovery and encapsulation overhead. After an approved correction, test a newly created Pod with both small and large responses.

Do not assume every remote flow uses the tunnel. DirectRouting can bypass encapsulation for peers on the same subnet. Keep both directions in the test.

</details>

Terminal help: `startexam help J3`

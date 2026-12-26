**Written checkpoint.** No cluster resources are provisioned.

Requests to a local Pod succeed, while requests to the same server on worker `node01` succeed from `node01` but time out from `controlplane`. In a second test, small responses succeed while large responses stall.
- Investigate the two symptoms separately.

### Question

Which interface parameter should you compare if only large transfers stall?

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/J3.answer`.

Select **Check** when finished.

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
k get node node01 -o yaml | grep -E 'flannel|podCIDR'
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

Terminal help: startexam help J3

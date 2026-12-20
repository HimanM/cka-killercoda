## J4 · IP allocation or a broken route?

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Two Calico labs show different failures. One reports exhaustion during sandbox creation. In the other, Pods have IPs and local connections work, but a node reports BIRD is not ready.

**Question**

Address allocator acronym, then Linux command to list IPv4 routes

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J4.answer`

Select **Check** after solving. For details run `verifyexam J4`. Read the prompt again with `cat ~/J4.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A VXLAN-only deployment can be healthy without a BGP mesh. Identify the chosen networking mode first. A populated Node.spec.podCIDR alone cannot prove that Calico IPAM has free addresses.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read FailedCreatePodSandBox for the exact plugin and operation. Compare the affected node’s configuration and allocation range with a working node. Preserve live allocations and test a fresh sandbox after repair.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network plugins**. Choose [Network Plugins](https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/), then use Ctrl+F for `CNI`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/J4.answer`

```plain
IPAM ip route
```{{copy}}

**Case A   A new Pod cannot obtain an address**

```bash
alias k=kubectl
k get pods -A -o wide | grep -E 'calico|tigera'
k api-resources | grep -E 'ippools|ipamblocks|tigerastatus'
k get ippools.crd.projectcalico.org -o yaml
k -n shop describe pod queue-0
```{{copy}}

Use the discovered API group. On installations with a matching calicoctl and permissions, use calicoctl ipam show --show-blocks. Check whether the pool is disabled, depleted or restricted to another set of nodes. Compare the workload’s pool annotations and node labels with the intended allocation.

If a recent node label change excluded w2 from the only eligible pool, restore the documented label after confirming the placement impact. Verify a fresh Pod obtains an address in the intended range. Avoid deleting allocation blocks by hand.

**Case B   An expected BGP peer is down**

```bash
alias k=kubectl
k -n calico-system get pods -o wide
k -n calico-system logs calico-node-abcde -c calico-node --tail=60
k get bgppeers.crd.projectcalico.org -o yaml
```{{copy}}

Replace the namespace and Pod name. On the affected node, when available, run the following.

```bash
sudo calicoctl node status
ip route get 10.0.0.12
sudo ss -tn | grep ':179'
```{{copy}}

For a confirmed BGP design, compare the peer IP and AS number. If a new firewall rule blocked the configured peer, restore TCP 179 between those peers. Expect Established, the remote route and successful direct Pod traffic.

A VXLAN-only deployment can be healthy without a BGP mesh. Identify the chosen networking mode first. A populated Node.spec.podCIDR alone cannot prove that Calico IPAM has free addresses.

**Read node networking evidence alongside CNI logs**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  podCIDR: 10.244.1.0/24
status:
  conditions:
    - type: Ready
      status: "False"
      reason: KubeletNotReady
```

</details>

Terminal help: `startexam help J4`

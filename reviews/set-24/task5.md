## L25a · IP pools and remote Pod paths

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Network 03   /   Agents are Ready. One worker cannot allocate any more addresses, although its Node object still lists a Pod CIDR.

**Question**

Give the allocation subsystem acronym and Node spec field containing one assigned network range

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L25a.answer`

Select **Check** after solving. For details run `verifyexam L25a`. Read the prompt again with `cat ~/L25a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read FailedCreatePodSandBox for the exact plugin and operation. Compare the affected node’s configuration and allocation range with a working node. Preserve live allocations and test a fresh sandbox after repair.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network plugins**. Choose [Network Plugins](https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/), then use Ctrl+F for `CNI`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L25a.answer`

```plain
IPAM podCIDR
```{{copy}}

```bash
alias k=kubectl
k describe node w2
k get ciliumnodes -o yaml
k -n kube-system logs ds/cilium --tail=50
```{{copy}}

Identify the IPAM mode first. For cluster-pool IPAM inspect the CiliumNode allocation and operator events. Examine the agent Pod on the affected worker. Follow the allocator’s supported expansion procedure if exhausted. Verify fresh allocations without deleting existing leases.

</details>

Terminal help: `startexam help L25a`

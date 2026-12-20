## N22 · Replace a CNI without guessing what survived

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A lab owner wants to replace Flannel. A separate production team asks whether the same steps apply while preserving workloads. Separate teardown, installation and migration.

**Question**

Which standard node directory contains the old CNI configuration files?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N22.answer`

Select **Check** after solving. For details run `verifyexam N22`. Read the prompt again with `cat ~/N22.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Keep the rollback copy. Never flush a node’s entire firewall, remove all plugin state or indiscriminately delete interfaces as a connectivity fix.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the selected CNI configuration, node agent and plugin binaries before making a change. Existing sandboxes may survive an agent outage. A new Pod obtaining an address and resolving a name is stronger evidence.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network plugins**. Choose [Network Plugins](https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/), then use Ctrl+F for `CNI`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/N22.answer`

```plain
/etc/cni/net.d
```{{copy}}

**01   Establish the current owner**

```bash
alias k=kubectl
k get deploy,ds -A
k get pods -A -o wide
helm list -A
sudo ls -la /etc/cni/net.d
sudo ls -la /var/lib/cni
ip -br link
ip route
```{{copy}}

Record the original release files, agent configuration, node Pod CIDRs, routes, DNS, proxy mode and policy implementation. Preserve an independent console and recovery path in case node connectivity fails.

**02   Choose the least disruptive valid path**

Situation · Action  

Disposable cluster · When explicitly authorized, preserve any needed backups and recreate from a clean lab image. Recheck CIDR separation. Install one chosen primary network and rejoin workers.  

Planned decommission · Identify the exact release. After workloads and dependencies are accounted for, remove the original release with its owner. Inspect every affected node for an obsolete conflist and installer state.  

Workloads must survive · Follow the provider’s supported migration sequence, including spare capacity, drains, Pod recreation, address management, rollback points and maintenance window.  

**03   One retired lab node**

Only after a planned cutover with workloads stopped and a verified replacement, preserve the identified stale file outside the active directory. This example assumes the exact name below.

```bash
sudo mkdir -m 700 /root/old-cni
sudo mv /etc/cni/net.d/10-flannel.conflist /root/old-cni/
sudo ls -la /etc/cni/net.d
```{{copy}}

Verify fresh same-node and cross-node Pod traffic, DNS, ClusterIP, NodePort and policy. Control-plane reset can leave CNI files, kubeconfigs and host packet state.

Keep the rollback copy. Never flush a node’s entire firewall, remove all plugin state or indiscriminately delete interfaces as a connectivity fix.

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

Terminal help: `startexam help N22`

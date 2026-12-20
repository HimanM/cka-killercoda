## L6b · Two ways to lose policy connectivity

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 32   /   The Tigera operator is Ready. New Pods still fail to obtain addresses on w2.

**Question**

Name the standard Calico node DaemonSet and IP allocation subsystem acronym

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L6b.answer`

Select **Check** after solving. For details run `verifyexam L6b`. Read the prompt again with `cat ~/L6b.txt`. Verify runtime behavior separately.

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

Save this line in `~/L6b.answer`

```plain
calico-node IPAM
```{{copy}}

```bash
alias k=kubectl
k get tigerastatus
k -n calico-system get ds,pods -o wide
k get ippools.crd.projectcalico.org -o yaml
```{{copy}}

Use discovery for the installed API group. Correlate sandbox errors on w2 with calico-node readiness, the enabled pools, node selectors and available blocks. Repair the observed mismatch in the owning Installation or IP pool. Verify a new Pod receives an address and passes a cross-node test.

A healthy operator only proves that process is running. Verify its managed components on the affected node.

</details>

Terminal help: `startexam help L6b`

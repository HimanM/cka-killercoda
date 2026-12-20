## N20 · Choose one CNI installation path

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A fresh kubeadm lab needs networking. Compare two supplied installation methods. Use the one named in the task. Never apply both to the same live lab.

**Question**

How many independent primary Pod networks should be installed in this exercise? Give a digit

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N20.answer`

Select **Check** after solving. For details run `verifyexam N20`. Read the prompt again with `cat ~/N20.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Wait for CRDs to establish before creating their instances. Review pool CIDR, encapsulation and node selectors before the last create. Verify new Pods on different nodes and both outcomes of a policy test.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the selected CNI configuration, node agent and plugin binaries before making a change. Existing sandboxes may survive an agent outage. A new Pod obtaining an address and resolving a name is stronger evidence.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network plugins**. Choose [Network Plugins](https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/), then use Ctrl+F for `CNI`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/N20.answer`

```plain
1
```{{copy}}

**01   Inspect the cluster before installation**

```bash
alias k=kubectl
k get nodes -o wide
k get ds -A
k get pods -A -o wide
sudo ls -l /etc/cni/net.d
sudo ls -l /opt/cni/bin
```{{copy}}

The runtime creates a sandbox and invokes the configured CNI chain. The plugin connects its interface, assigns an address through IPAM and sets up routes. A policy-capable implementation can separately enforce NetworkPolicy.

**02   Flannel with Kubernetes node CIDRs**

For a new cluster the common initialization example is kubeadm init --pod-network-cidr=10.244.0.0/16. Use the assigned, version-matched local manifest. Inspect net-conf.json before applying it.

```bash
grep -A10 'net-conf.json' kube-flannel.yml
k apply -f kube-flannel.yml
k -n kube-flannel get cm kube-flannel-cfg -o yaml
k -n kube-flannel get ds,pods -o wide
k get nodes -o wide
```{{copy}}

Compare Network with the cluster’s intended Pod range and check per-node allocations. Flannel alone provides networking without Kubernetes NetworkPolicy enforcement. J13 tests this distinction.

**03   Calico with a supplied operator bundle**

In a separate lab, select the CRD bundle supported by the assigned Kubernetes and Calico versions. For the v3.33.1 example on v1.37 inspect the supplied v3_projectcalico_org.yaml and the operator manifest first.

```bash
alias k=kubectl
k create -f v3_projectcalico_org.yaml
k create -f tigera-operator.yaml
vi custom-resources.yaml
k create -f custom-resources.yaml
k get tigerastatus
k -n calico-system get pods -o wide
```{{copy}}

Wait for CRDs to establish before creating their instances. Review pool CIDR, encapsulation and node selectors before the last create. Verify new Pods on different nodes and both outcomes of a policy test.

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

Terminal help: `startexam help N20`

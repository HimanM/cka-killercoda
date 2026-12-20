## N13 · Render a CNI before installing it

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A new kubeadm cluster keeps kube-proxy. Render Cilium chart 1.20.6 using cluster-pool IPAM with IPv4 pool 10.244.0.0/16 and per-node /24 blocks. Confirm the effective values before installing.

**Question**

Give the kubeProxyReplacement value and the per-node numeric IPv4 prefix length

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N13.answer`

Select **Check** after solving. For details run `verifyexam N13`. Read the prompt again with `cat ~/N13.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use CiliumNode allocations for this IPAM mode. If kube-proxy is deliberately absent, verify the replacement configuration and direct API host and port. Do not disable admission controls to make a render pass.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the cluster address plan and proxy ownership before rendering values. A successful chart render does not prove the kernel, privileges or address pools are compatible. Compare actual per-node allocations after installation.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network plugins**. Choose [Network Plugins](https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/), then use Ctrl+F for `CNI`.

[helm install](https://helm.sh/docs/helm/helm_install/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/N13.answer`

```plain
false 24
```{{copy}}

**cilium-values.yaml**

```yaml
kubeProxyReplacement: false
ipam:
  mode: cluster-pool
  operator:
    clusterPoolIPv4PodCIDRList:
      - 10.244.0.0/16
    clusterPoolIPv4MaskSize: 24
```{{copy}}

Chart download for separate practice only. On an exam host use the chart location supplied with the task. Read the installed chart values with helm show values.

```bash
helm repo add cilium https://helm.cilium.io/
helm repo update cilium
helm template cilium cilium/cilium --version 1.20.6 \
  -n kube-system --kube-version 1.37.0 -f cilium-values.yaml \
  > /tmp/cilium.yaml
grep -E 'cluster-pool-ipv4|kube-proxy-replacement' /tmp/cilium.yaml
```{{copy}}

**What the test exposed**

The render contained the requested pool, mask and disabled replacement. The restricted API lab rejected a privileged init container in the agent DaemonSet. An earlier dry run also lacked cilium-secrets because a dry-run Namespace is never persisted. These errors require different responses.

**Install only on an appropriate fresh lab**

Confirm compatibility, kernel features, privileges, the absence of a competing Pod network and the selected IP ranges. Use the task-provided chart source during a restricted exam.

```bash
helm install cilium cilium/cilium --version 1.20.6 \
  -n kube-system -f cilium-values.yaml
kubectl -n kube-system rollout status ds/cilium
kubectl get ciliumnodes -o yaml
kubectl get nodes
```{{copy}}

Use CiliumNode allocations for this IPAM mode. If kube-proxy is deliberately absent, verify the replacement configuration and direct API host and port. Do not disable admission controls to make a render pass.

</details>

Terminal help: `startexam help N13`

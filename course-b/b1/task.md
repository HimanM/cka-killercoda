Pod networking is down on `controlplane` and `node01`. Reinstall Helm release `cilium` in namespace `kube-system` using `~/network/cilium.tgz` and `~/network/values.yaml`. Keep both original nodes and Pod `probe` in namespace `drill` intact, restore both nodes to `Ready`, and verify DNS resolution of `kubernetes.default.svc.cluster.local` from `probe`.

Work from `controlplane`. Cilium handles Service routing; keep `kube-proxy` absent and preserve the supplied settings.

Select **Check** when finished.

<details><summary>Tip</summary>

A working API can coexist with failed Pod networking. Compare the Ready message on each node with the CNI configuration and the Helm release list.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the selected CNI configuration, node agent and plugin binaries before making a change. Existing sandboxes may survive an agent outage. A new Pod obtaining an address and resolving a name is stronger evidence.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network plugins**. Choose [Network Plugins](https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/), then use Ctrl+F for `CNI`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

The API server uses host networking. New Pod sandboxes need a CNI plugin. Check the two kubelets and the missing release first.

```bash
kubectl get nodes
kubectl describe node node01 | grep NetworkPluginNotReady
kubectl -n kube-system get ds
helm list -n kube-system
ls ~/network
```{{copy}}

Use the local chart and values together. The values provide a direct API endpoint while Service routing is unavailable. Wait for both agents and the operator.

```bash
helm install cilium ~/network/cilium.tgz -n kube-system \
  -f ~/network/values.yaml
kubectl -n kube-system rollout status ds/cilium --timeout=240s
kubectl -n kube-system rollout status deploy/cilium-operator
kubectl wait nodes --all --for=condition=Ready --timeout=180s
```{{copy}}

Wait for the original probe to get a Pod IP. Compare the lookup answer with the Kubernetes Service IP. The DNS server address is a different value.

```bash
kubectl -n kube-system rollout status deploy/coredns
kubectl -n drill wait pod/probe --for=condition=Ready --timeout=180s
kubectl -n drill get pod probe -o wide
kubectl -n default get svc kubernetes
kubectl -n drill exec probe -- nslookup kubernetes.default.svc.cluster.local
```{{copy}}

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

Terminal help: startexam help B1

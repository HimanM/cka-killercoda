#### Network 01   /   All nodes are NotReady after init. The runtime reports NetworkPluginNotReady. Decide whether to install a plugin.

Install the supplied ~/fault/flannel.yaml and confirm Pod networking and DNS from drill/probe. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** or run `verifyexam L24a`.

<details><summary>Tip</summary>

Check node readiness and the configured Pod range. The supplied manifest matches this isolated cluster.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the selected CNI configuration, node agent and plugin binaries before making a change. Existing sandboxes may survive an agent outage. A new Pod obtaining an address and resolving a name is stronger evidence.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network plugins**. Choose [Network Plugins](https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/), then use Ctrl+F for `CNI`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.

Check for an existing network before installing Flannel. The node Pod CIDR must fit within the supplied network.

```bash
kubectl get ds -A
kubectl get node exam-control-plane -o jsonpath='{.spec.podCIDR}'
grep Network ~/fault/flannel.yaml
kubectl apply -f ~/fault/flannel.yaml
kubectl -n kube-flannel rollout status ds/kube-flannel-ds
kubectl wait nodes --all --for=condition=Ready --timeout=180s
kubectl -n kube-system rollout status deploy/coredns
kubectl -n drill wait pod/probe --for=condition=Ready --timeout=180s
kubectl -n drill get pod probe -o wide
kubectl -n drill exec probe -- nslookup kubernetes.default.svc.cluster.local
```{{copy}}

A Pod IP proves address allocation. The lookup also exercises DNS Service routing. Flannel alone does not enforce NetworkPolicy.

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

Terminal help: `startexam help L24a`

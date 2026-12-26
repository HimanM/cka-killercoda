Pod `waiting` in namespace `drill` cannot allocate an IP address on `exam-worker` even though the node lists a `podCIDR`. On `exam-worker`, repair `/etc/cni/net.d/10-flannel.conflist` using the original file under `/root` without clearing existing leases, and bring Pod `waiting` online.

Use cluster context `kind-exam` (environment file `~/fault/env`) with nodes `exam-control-plane` and `exam-worker`. Never clear existing IPAM leases.

Select **Check** when finished.

<details><summary>Tip</summary>

Compare host-local allocation ranges with the worker Pod CIDR.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read FailedCreatePodSandBox for the exact plugin and operation. Compare the affected node’s configuration and allocation range with a working node. Preserve live allocations and test a fresh sandbox after repair.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network plugins**. Choose [Network Plugins](https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/), then use Ctrl+F for `CNI`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
docker exec -it exam-worker bash
cp /root/10-flannel.conflist /etc/cni/net.d/10-flannel.conflist
exit
kubectl -n drill get pods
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

Terminal help: startexam help L25a

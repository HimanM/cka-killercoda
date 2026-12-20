## J2 · A Pod has no IP address

After worker w2 was rebuilt, new Pods stay in ContainerCreating. Older Pods on w1 still serve requests. Events mention FailedCreatePodSandBox. Decide whether editing the Service can help.

Recover CNI ADD on exam-worker. A misplaced plugin is under /root on that node. Recover drill/waiting without deleting the cluster. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam J2`. Read the prompt again with `cat ~/J2.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Read sandbox errors before checking the worker plugin path.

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
mv /root/bridge /opt/cni/bin/bridge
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

Terminal help: `startexam help J2`

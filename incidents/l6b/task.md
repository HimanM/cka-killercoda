## L6b · Two ways to lose policy connectivity

Repair 32   /   The Tigera operator is Ready. New Pods still fail to obtain addresses on w2.

Adapted lab. Offline Calico configuration case. Inspect ~/events.txt then fix node selection in ~/calico-node.yaml so the DaemonSet covers the listed worker. Validate locally. Do not install Calico.

Select **Check** after solving. For details run `verifyexam L6b`. Read the prompt again with `cat ~/L6b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare node labels with the selector.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read FailedCreatePodSandBox for the exact plugin and operation. Compare the affected node’s configuration and allocation range with a working node. Preserve live allocations and test a fresh sandbox after repair.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network plugins**. Choose [Network Plugins](https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/), then use Ctrl+F for `CNI`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
cat ~/events.txt
vi ~/calico-node.yaml
```{{copy}}

Remove pool: general under nodeSelector. Keep the Linux label. Leave the live CNI untouched.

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

Terminal help: `startexam help L6b`

## L10a · Binding failure or mount failure

Repair 15   /   Claim reports is Pending. Its class delays binding and a consumer names a node directly.

In shop replace the reports Pod using nodeSelector for the worker hostname. Keep PVC reports, its class and the mount at /reports. Use ~/reports.yaml as a starting point.

Select **Check** after solving. For details run `verifyexam L10a`. Read the prompt again with `cat ~/L10a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Let the scheduler select the node so binding can proceed.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the volume’s node affinity with the consumer’s placement constraints. Delayed binding needs a schedulable consumer. A forced nodeName bypasses the scheduler that selects the volume.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **storage classes**. Choose [Storage Classes](https://kubernetes.io/docs/concepts/storage/storage-classes/), then use Ctrl+F for `WaitForFirstConsumer`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl get nodes -L kubernetes.io/hostname
vi ~/reports.yaml
kubectl -n shop delete pod reports
kubectl create -f ~/reports.yaml
```{{copy}}

Remove nodeName. Add spec.nodeSelector with kubernetes.io/hostname set to the worker label. Keep the existing claim.

**Inspect the StorageClass binding and expansion settings**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
kind: StorageClass
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

</details>

Terminal help: `startexam help L10a`

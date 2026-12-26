Deployment `web` in namespace `shop` has `3` desired replicas, each requesting `900m` CPU, and cannot create Pods under ResourceQuota `budget` (`2100m` total CPU requests). Adjust the CPU request per replica on Deployment `web` to the largest equal integer number of millicores that allows all `3` replicas to fit.

Keep ResourceQuota `budget` at `2100m` in namespace `shop` and verify all `3` replicas become `Ready`.

Select **Check** when finished.

<details><summary>Tip</summary>

Subtract reserved requests, then divide by three.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare total requests with allocatable capacity after reservations and existing workloads. The scheduler uses requested resources even when current usage is low. Multiply the per-replica figure before deciding the workload fits.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **resource management containers**. Choose [Resource Management for Pods and Containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/), then use Ctrl+F for `requests`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n shop set resources deploy/web --requests=cpu=700m
```{{copy}}

**Compare requests and limits in the same container**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
resources:
  requests:
    cpu: 200m
    memory: 64Mi
  limits:
    memory: 256Mi
```

</details>

Terminal help: startexam help L1a

Deployment `web` in namespace `shop` is stalled mid-rollout under ResourceQuota `slots` (`3` Pods maximum). Complete the rollout to `3` updated replicas while keeping ResourceQuota `slots` unchanged and maintaining at least `2` available replicas during the update.

Allow zero surge and at most one unavailable Pod in the rolling update strategy of Deployment `web` in namespace `shop`.

Select **Check** when finished.

<details><summary>Tip</summary>

There is no room for a surge Pod.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare current capacity with maximum surge and allowed unavailability. A quota can block an extra Pod. Confirm the rollout reaches the updated count while respecting the minimum available replicas.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `maxSurge`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n shop edit deploy web
kubectl -n shop rollout status deploy/web
```{{copy}}

Set strategy.rollingUpdate.maxSurge to 0 and maxUnavailable to 1.

**Compare desired, updated and available replicas**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  replicas: 3
status:
  updatedReplicas: 3
  availableReplicas: 2
```

</details>

Terminal help: startexam help L1b

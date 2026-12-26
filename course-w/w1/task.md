Update the `nginx` container image of Deployment `web` in namespace `shop` to `nginx:1.28`.
- Configure the `RollingUpdate` strategy with `maxUnavailable` `0` and `maxSurge` `1` so at least `2` replicas remain ready during the rollout.

Keep `2` replicas on Deployment `web` in namespace `shop`. Ensure the rollout completes and both replicas are Ready.

Select **Check** when finished.

<details><summary>Tip</summary>

A Deployment owns ReplicaSets, which own Pods. Change the Deployment template. Direct edits to a replacement Pod disappear on the next rollout.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare current capacity with maximum surge and allowed unavailability. A quota can block an extra Pod. Confirm the rollout reaches the updated count while respecting the minimum available replicas.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `maxSurge`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Choose a rollout budget**

maxUnavailable limits how many desired replicas may be unavailable. maxSurge permits temporary extra Pods. With two replicas and a requirement to keep both available, set zero unavailable and one surge. This cannot protect against independent node failures.

```bash
kubectl -n shop rollout history deploy/web
kubectl -n shop rollout history deploy/web --revision=2
kubectl -n shop patch deploy web --type=merge -p \
  '{"spec":{"strategy":{"type":"RollingUpdate","rollingUpdate":{
    "maxSurge":1,"maxUnavailable":0}}}}'
kubectl -n shop set image deployment/web nginx=nginx:1.28
kubectl -n shop rollout status deployment/web --timeout=90s
kubectl -n shop get rs,pods -l app=web
```{{copy}}

**If the rollout stalls**

Inspect the newest Pod. FailedScheduling may mean no surge capacity, ImagePullBackOff may mean a tag or credential problem, and Running with zero Ready may mean a failing probe. A CLI timeout does not undo the change.

```bash
kubectl -n shop describe deploy web
kubectl -n shop get events --sort-by=.metadata.creationTimestamp
kubectl -n shop rollout undo deployment/web --to-revision=2
kubectl -n shop rollout status deployment/web
kubectl -n shop get deploy web \
  -o jsonpath='{.spec.template.spec.containers[*].image}{"\n"}'
```{{copy}}

Confirm the intended image, available replica count and application response. Deployment rollback restores the Pod template from the selected history. It does not restore the contents of a separately edited ConfigMap.

A Deployment owns ReplicaSets, which own Pods. Change the Deployment template. Direct edits to a replacement Pod disappear on the next rollout.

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

Terminal help: startexam help W1

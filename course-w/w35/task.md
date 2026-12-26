Deployment `cache` in namespace `studio` currently has `0` replicas:
- Scale Deployment `cache` to `3` Ready replicas.
- Set the `RollingUpdate` strategy with literal percentage values `maxUnavailable` `25%` and `maxSurge` `50%`.
- Upgrade container `app` to image `nginx:1.28` and preserve Deployment `cache`.

Select **Check** when finished.

<details><summary>Tip</summary>

Inspect desired replicas and paused separately. Resuming a Deployment with a desired count of zero creates no Pods.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

RollingUpdate rounds unavailable replicas down and surge replicas up. With three desired replicas this budget permits zero unavailable and two extra.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `maxSurge`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Restore the serving baseline**

```bash
kubectl -n studio get deploy cache -o yaml
kubectl -n studio scale deployment cache --replicas=3
kubectl -n studio rollout status deploy/cache
kubectl -n studio edit deployment cache
```{{copy}}

The desired count was zero. In the editor set spec.strategy as below. Keep the image unchanged until the budget has been accepted.

**Replacement under spec**

```yaml
strategy:
  type: RollingUpdate
  rollingUpdate:
    maxUnavailable: 25%
    maxSurge: 50%
```{{copy}}

**02   Roll the new template**

```bash
kubectl -n studio set image deployment/cache app=nginx:1.28
kubectl -n studio rollout status deploy/cache
kubectl -n studio get rs
kubectl -n studio get deploy cache -o wide
```{{copy}}

Verify three Ready replicas and the correct image. The percentages continue to apply if the desired count changes. Fixed counts that happen to match today would behave differently later.

</details>

Terminal help: startexam help W35

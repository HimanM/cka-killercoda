In namespace `studio`, inspect the rollout history of Deployment `site`:
- Save the count of retained revisions and the container image from revision `2` in `count,image` format to `~/history.txt`.
- Roll back Deployment `site` to revision `2` and scale it to `3` Ready replicas.
- Preserve Deployment `site`.

Select **Check** when finished.

<details><summary>Tip</summary>

Count rows before changing the workload. Revision identifiers may have gaps after a rollback.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

A restored template becomes the current revision. Use historical output before the change, then compare the active template and available replicas.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `rollout history`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Record the evidence**

```bash
kubectl -n studio rollout history deploy/site
kubectl -n studio rollout history deploy/site --revision=2
echo '3,nginx:1.28' > ~/history.txt
```{{copy}}

The three seeded template revisions are distinct. Read the image under the second revision’s Pod template. The running image shown by get deployment describes the latest revision instead.

**02   Restore before scaling**

```bash
kubectl -n studio rollout undo deploy/site --to-revision=2
kubectl -n studio rollout status deploy/site
kubectl -n studio scale deploy/site --replicas=3
kubectl -n studio rollout status deploy/site
kubectl -n studio get deploy site -o wide
kubectl -n studio rollout history deploy/site
```{{copy}}

The restored ReplicaSet should serve three replicas. Its revision annotation advances. Scaling alone changes desired replicas without creating another Pod template revision. The check verifies the original ReplicaSet identity and the saved historical result.

**Historical application image**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
containers:
  - name: app
    image: nginx:1.28
```

</details>

Terminal help: startexam help W32

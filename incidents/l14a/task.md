## L14a · Stale values after a rollout

Repair 21   /   A worker was terminated after its memory limit dropped. Decide whether the event was a container OOM or node eviction.

In shop diagnose Deployment worker. Give it a 64Mi memory limit and keep the command, image and memory request unchanged. Verify a healthy replacement.

Select **Check** after solving. For details run `verifyexam L14a`. Read the prompt again with `cat ~/L14a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Read the last terminated state.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the previous termination reason and the configured limit. CPU requests influence placement, while a memory limit can cause termination. Check the replacement container under the same command and workload.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **resource management containers**. Choose [Resource Management for Pods and Containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/), then use Ctrl+F for `memory`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n shop describe pod -l app=worker
kubectl -n shop set resources deploy/worker -c app --limits=memory=64Mi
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

Terminal help: `startexam help L14a`

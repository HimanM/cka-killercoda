## L14a · Stale values after a rollout

Repair 21   /   A worker was terminated after its memory limit dropped. Decide whether the event was a container OOM or node eviction.

In shop diagnose Deployment worker. Give it a 64Mi memory limit and keep the command, image and memory request unchanged. Verify a healthy replacement.

Select **Check** after solving. For details run `verifyexam L14a`. Read the prompt again with `cat ~/L14a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Read the last terminated state.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n shop describe pod -l app=worker
kubectl -n shop set resources deploy/worker -c app --limits=memory=64Mi
```{{copy}}

</details>

Terminal help: `startexam help L14a`

## q10 · Application repair

Set CPU request 100m and memory limit 128Mi on the nginx container of web. Retain the previous MODE reference when doing the full set. Verify the rollout.

Keep the original web Deployment and clients. Verify the intended behavior in addition to the object.

Select **Check** after solving. For details run `verifyexam q10`. Read the prompt again with `cat ~/q10.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with verifyexam cka-mock 2. See K17 for the answer key and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

Answer B5   Preserve the earlier environment

```bash
kubectl -n repair set resources deployment/web -c nginx \
  --requests=cpu=100m --limits=memory=128Mi
kubectl -n repair rollout status deployment/web
kubectl -n repair exec deploy/web -- printenv MODE
kubectl -n repair get deployment web -o yaml
```{{copy}}

> **Tip** Check HTTP, prod, denied Secret read, policy behavior and resources. In a standalone q10 attempt, skip the MODE check because q7 was never assigned.

</details>

Terminal help: `startexam help q10`

## L3b · A failed start and a failed pull

Repair 05   /   An update stalls before a container starts. Decide whether to repair an image tag or registry credentials.

Recover shop/web with nginx:1.27 without adding credentials.

Select **Check** after solving. For details run `verifyexam L3b`. Read the prompt again with `cat ~/L3b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Read the image pull event.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n shop set image deploy/web web=nginx:1.27
kubectl -n shop rollout status deploy/web
```{{copy}}

</details>

Terminal help: `startexam help L3b`

## L12a · Unknown targets and an idle queue

Repair 18   /   The HPA target is unknown even though top shows CPU use. A sidecar was added in the latest deployment.

Set a 50m CPU request on the proxy sidecar of shop/web. Preserve the app request and the CPU HPA. This exercise checks requests, even on a host without Metrics Server.

Select **Check** after solving. For details run `verifyexam L12a`. Read the prompt again with `cat ~/L12a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect requests on every container.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n shop set resources deploy/web -c proxy --requests=cpu=50m
```{{copy}}

</details>

Terminal help: `startexam help L12a`

## L3a · A failed start and a failed pull

Repair 04   /   Pod checkout restarts every few seconds after a command edit. The current log is empty.

Inspect previous app logs for shop/checkout. Save those logs to ~/previous.log and fix the Deployment so both containers are Ready. Keep the app and sidecar names.

Select **Check** after solving. For details run `verifyexam L3a`. Read the prompt again with `cat ~/L3a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Look for the previous container instance.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n shop logs deploy/checkout -c app --previous > ~/previous.log
kubectl -n shop edit deploy checkout
kubectl -n shop rollout status deploy/checkout
```{{copy}}

Set app command to ["sleep","7200"]. Keep the second container. Metrics may be unavailable.

</details>

Terminal help: `startexam help L3a`

## T10 · Read the last failure and measure load

Pod checkout in shop has two containers. Save the last failed app instance’s logs to /tmp/previous.log. Find the highest-CPU Pod in shop and decide whether a memory limit caused the restart.

Inspect previous app logs for shop/checkout. Save those logs to ~/previous.log and fix the Deployment so both containers are Ready. Keep the app and sidecar names. Only the restart and log capture are graded. Use ~/previous.log for this variant.

Select **Check** after solving. For details run `verifyexam T10`. Read the prompt again with `cat ~/T10.txt`. Verify runtime behavior separately.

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

Terminal help: `startexam help T10`

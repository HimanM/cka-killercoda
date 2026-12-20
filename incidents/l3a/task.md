## L3a · A failed start and a failed pull

Repair 04   /   Pod checkout restarts every few seconds after a command edit. The current log is empty.

Inspect previous app logs for shop/checkout. Save those logs to ~/previous.log and fix the Deployment so both containers are Ready. Keep the app and sidecar names.

Select **Check** after solving. For details run `verifyexam L3a`. Read the prompt again with `cat ~/L3a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Look for the previous container instance.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Identify the restarting container from its status. Read the previous instance quickly, then compare its last termination reason and exit code. Capture only the requested stream in the answer file.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **kubectl logs**. Choose [kubectl logs](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_logs/), then use Ctrl+F for `previous`.

**Worked solution**

```bash
kubectl -n shop logs deploy/checkout -c app --previous > ~/previous.log
kubectl -n shop edit deploy checkout
kubectl -n shop rollout status deploy/checkout
```{{copy}}

Set app command to ["sleep","7200"]. Keep the second container. Metrics may be unavailable.

</details>

Terminal help: `startexam help L3a`

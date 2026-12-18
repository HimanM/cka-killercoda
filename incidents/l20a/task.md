## L20a · Sidecar paths and admission rules

Repair 34   /   A log reader is running but silent. The writer reports successful writes.

In shop make both containers in Deployment logs share the writer’s log. Retain their commands. Prove the reader now prints invoice.

Select **Check** after solving. For details run `verifyexam L20a`. Read the prompt again with `cat ~/L20a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare both volumeMount names.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n shop edit deploy logs
kubectl -n shop logs deploy/logs -c reader
```{{copy}}

Point the reader volumeMount at shared as well.

</details>

Terminal help: `startexam help L20a`

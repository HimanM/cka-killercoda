## L20a · Sidecar paths and admission rules

Repair 34   /   A log reader is running but silent. The writer reports successful writes.

In shop make both containers in Deployment logs share the writer’s log. Retain their commands. Prove the reader now prints invoice.

Select **Check** after solving. For details run `verifyexam L20a`. Read the prompt again with `cat ~/L20a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare both volumeMount names.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare both mount names, directories and the filename the reader follows. Containers share a network namespace but have separate root filesystems. Matching volume mounts connect the writer and reader.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **sidecar containers**. Choose [Sidecar Containers](https://kubernetes.io/docs/concepts/workloads/pods/sidecar-containers/), then use Ctrl+F for `volumeMounts`.

**Worked solution**

```bash
kubectl -n shop edit deploy logs
kubectl -n shop logs deploy/logs -c reader
```{{copy}}

Point the reader volumeMount at shared as well.

</details>

Terminal help: `startexam help L20a`

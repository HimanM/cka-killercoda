## W7 · Recover a shared-log sidecar

Create a Pod in shop with a writer and a reader. On each writer start append one tick to /var/log/app.log. Have reader stream the shared file. Preserve data across container restarts within the Pod.

Name the Pod logger. Mount one emptyDir at /var/log for writer and /logs for reader.

Select **Check** after solving. For details run `verifyexam W7`. Read the prompt again with `cat ~/W7.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

This example uses two regular containers. When a native sidecar is required, use an initContainers entry with restartPolicy set to Always. This also lets a Job complete after its main work ends.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare both mount names, directories and the filename the reader follows. Containers share a network namespace but have separate root filesystems. Matching volume mounts connect the writer and reader.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **sidecar containers**. Choose [Sidecar Containers](https://kubernetes.io/docs/concepts/workloads/pods/sidecar-containers/), then use Ctrl+F for `volumeMounts`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**logger.yaml**

```yaml
apiVersion: v1
kind: Pod
metadata: {name: logger, namespace: shop}
spec:
  volumes:
    - name: logs
      emptyDir: {}
  containers:
    - name: writer
      image: busybox:1.36
      command: ["sh", "-c", "echo tick >> /var/log/app.log && sleep 60"]
      volumeMounts:
        - name: logs
          mountPath: /var/log
    - name: reader
      image: busybox:1.36
      command: ["tail", "-n+1", "-F", "/logs/app.log"]
      volumeMounts:
        - name: logs
          mountPath: /logs
```{{copy}}

**Verify the shared file**

```bash
kubectl apply -f logger.yaml
kubectl -n shop wait pod/logger --for=condition=Ready --timeout=90s
kubectl -n shop logs logger -c reader --tail=5
kubectl -n shop exec logger -c writer -- tail -2 /var/log/app.log
```{{copy}}

The writer appends one line then sleeps for a minute. Its normal exit triggers a container restart under the Pod’s default Always policy. The two mounts refer to one emptyDir.

This example uses two regular containers. When a native sidecar is required, use an initContainers entry with restartPolicy set to Always. This also lets a Job complete after its main work ends.

</details>

Terminal help: `startexam help W7`

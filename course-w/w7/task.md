Create Pod `logger` in namespace `shop` with two regular containers using image `busybox:1.36`:
- Container `writer`: mount `emptyDir` volume `logs` at `/var/log`, append a line containing `tick` to `/var/log/app.log` on each start, and exit so it restarts (for example, after sleeping `60` seconds).
- Container `reader`: mount the same `emptyDir` volume `logs` at `/logs` and stream `/logs/app.log` to standard output.

Confirm that previous `tick` lines in `/logs/app.log` survive a restart of container `writer` within Pod `logger`.

Select **Check** when finished.

<details><summary>Tip</summary>

Inspect the writer restart count and compare the log before and after it increases. A replacement Pod gets a fresh emptyDir.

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
kubectl -n shop get pod logger -o custom-columns=UID:.metadata.uid
kubectl -n shop get pod logger
kubectl -n shop logs logger -c reader --tail=5
kubectl -n shop exec logger -c writer -- tail -2 /var/log/app.log
```{{copy}}

The writer exits after a minute. Wait for its restart count to increase, then repeat the last four checks. Expect two tick lines and the same Pod UID. The shared emptyDir lives as long as the Pod.

This example uses two regular containers. When a native sidecar is required, use an initContainers entry with restartPolicy set to Always. This also lets a Job complete after its main work ends.

</details>

Terminal help: startexam help W7

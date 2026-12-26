Create Pod `logger` in namespace `shop` with two regular containers, `writer` and `reader`, both using image `busybox:1.36`. On each start, `writer` must append a line containing `tick` to `/var/log/app.log` and `reader` must stream the file to standard output.

Mount one `emptyDir` volume named `logs` at `/var/log` in container `writer` and `/logs` in container `reader`. Confirm previous lines survive a `writer` restart within this Pod.

Select **Check** when finished.

<details><summary>Tip</summary>

Mount the same `emptyDir` volume in both containers and confirm the Pod UID stays unchanged when `writer` restarts.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare both mount names, directories and the filename the reader follows. Containers share a network namespace but have separate root filesystems. Matching volume mounts connect the writer and reader.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **sidecar containers**. Choose [Sidecar Containers](https://kubernetes.io/docs/concepts/workloads/pods/sidecar-containers/), then use Ctrl+F for `volumeMounts`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**13   Share a file across containers**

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

```bash
alias k=kubectl
k apply -f logger.yaml
k -n shop wait pod/logger --for=condition=Ready --timeout=90s
k -n shop get pod logger -o jsonpath='{.metadata.uid}{"\n"}'
k -n shop exec logger -c reader -- wc -l /logs/app.log
k -n shop get pod logger -w
```{{copy}}

After about a minute the writer exits and restarts. When RESTARTS increases, press Ctrl+C and compare the Pod UID, line count and log.

```bash
alias k=kubectl
k -n shop get pod logger -o jsonpath='{.metadata.uid}{"\n"}'
k -n shop exec logger -c reader -- wc -l /logs/app.log
k -n shop logs logger -c reader --tail=5
```{{copy}}

Expect the same UID and an additional tick. The reader follows the file by name. Replacing the Pod would give it a different emptyDir.

</details>

Terminal help: startexam help m13

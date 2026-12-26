In namespace `shop`, Deployment `logs` runs containers `writer` and `reader`, but `reader` prints nothing because each container mounts a separate `emptyDir` volume at `/log`. Update Deployment `logs` so both containers share the writer's `/log` volume while retaining their commands, and prove `reader` prints `invoice`.

Keep both container commands unchanged on Deployment `logs` in namespace `shop`.

Select **Check** when finished.

<details><summary>Tip</summary>

Compare both volumeMount names.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare both mount names, directories and the filename the reader follows. Containers share a network namespace but have separate root filesystems. Matching volume mounts connect the writer and reader.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **sidecar containers**. Choose [Sidecar Containers](https://kubernetes.io/docs/concepts/workloads/pods/sidecar-containers/), then use Ctrl+F for `volumeMounts`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n shop get deploy logs -o yaml
kubectl -n shop logs deploy/logs -c reader --tail=5
```{{copy}}

Both containers use /log/file, but writer mounts shared and reader mounts other. Each emptyDir is a different filesystem. In reader’s volumeMounts change only the name from other to shared. Keep /log and both commands.

```bash
kubectl -n shop edit deploy logs
kubectl -n shop rollout status deploy/logs --timeout=120s
kubectl -n shop logs deploy/logs -c reader --tail=5
```{{copy}}

Allow a few seconds for a write. Expect invoice in the new reader’s output.

**Recognize the restart policy of a native sidecar**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
initContainers:
  - name: log-reader
    image: busybox:1.36
    restartPolicy: Always
    command: ["tail", "-F", "/logs/app.log"]
```

</details>

Terminal help: startexam help L20a

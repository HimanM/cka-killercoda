Create `Job` `audit-run` in namespace `shop` using image `busybox:1.36` for both containers and `restartPolicy` `Never`:
- Native sidecar (`initContainers` with `restartPolicy: Always`) named `reader`: mount `emptyDir` volume `reports` at `/out`, start first, and stream `/out/log` without blocking `Job` completion.
- Main container `task`: mount `emptyDir` volume `reports` at `/out`, write `complete` to `/out/log`, and exit `0`.

Confirm `Job` `audit-run` in namespace `shop` reaches `Complete` and container `reader` logs `complete`.

Select **Check** when finished.

<details><summary>Tip</summary>

If the application needs the sidecar to be ready before starting, configure a startup probe on the restartable init container. Starting a process alone does not prove its service is available.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Identify restartable init containers by their container-level restart policy. They overlap later phases. Count overlapping requests when finding the peak and verify that the main Job can still complete.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **sidecar containers**. Choose [Sidecar Containers](https://kubernetes.io/docs/concepts/workloads/pods/sidecar-containers/), then use Ctrl+F for `restartPolicy`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**native.yaml**

```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: audit-run
  namespace: shop
spec:
  template:
    spec:
      restartPolicy: Never
      volumes:
        - name: reports
          emptyDir: {}
      initContainers:
        - name: reader
          image: busybox:1.36
          restartPolicy: Always
          command: ["sh", "-c", "touch /out/log && tail -f /out/log"]
          volumeMounts:
            - {name: reports, mountPath: /out}
      containers:
        - name: task
          image: busybox:1.36
          command: ["sh", "-c", "echo complete >> /out/log && sleep 5"]
          volumeMounts:
            - {name: reports, mountPath: /out}
```{{copy}}

**Check the two different lifetimes**

```bash
kubectl apply -f native.yaml
kubectl -n shop wait job/audit-run --for=condition=Complete --timeout=120s
kubectl -n shop logs job/audit-run -c reader
kubectl -n shop get pods -l batch.kubernetes.io/job-name=audit-run
```{{copy}}

The restartable init container starts before the main container and can keep running alongside it. After the main task finishes, the sidecar can be terminated during Pod shutdown. An ordinary long-running second container could keep this Job open.

If the application needs the sidecar to be ready before starting, configure a startup probe on the restartable init container. Starting a process alone does not prove its service is available.

</details>

Terminal help: startexam help W12

Both namespaces `ops-blue` and `ops-green` run a Pod named `checkout` with containers `app` and `audit`:
- Locate the `ERROR` log line for `id=42` from the failed previous container instance.
- Save only that original log line in `~/trace.log`.
- Save `<namespace> <pod> <container>` as a single space-separated line in `~/source.txt`.

Preserve both `checkout` Pods without recreating them.

Select **Check** when finished.

<details><summary>Tip</summary>

A container can be running now and still have a nonzero restart count. Look at the last termination and use the matching container name.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

A log stream belongs to one container in one Pod. A label or request ID alone can match healthy requests and audit records. Locate the restart before exporting the original error.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl logs**. Choose [kubectl logs](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_logs/), then use Ctrl+F for `--previous`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Separate the Pod, container and instance**

```bash
kubectl get pods -A --field-selector metadata.name=checkout
kubectl -n ops-green describe pod checkout
kubectl -n ops-green logs checkout --all-containers --prefix
kubectl -n ops-green logs checkout -c app --previous
```{{copy}}

The green app container exited with code 12. Its replacement is waiting to retry. The audit stream also contains id=42, but that line is an acknowledgement. Only the previous app stream contains the error and the trace value for this session.

**02   Export the original line**

```bash
kubectl -n ops-green logs checkout -c app --previous \
  | grep '^ERROR id=42 ' > ~/trace.log
echo 'ops-green checkout app' > ~/source.txt
wc -l ~/trace.log
cat ~/trace.log
```{{copy}}

Expect one line. Prefixes and timestamps help during triage but change the saved text. A plain redirection captures standard output. Keep diagnostic errors out of the evidence file. A further restart can displace the log you need.

**Locate the terminated instance**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
status:
  containerStatuses:
    - name: app
      restartCount: 1
      lastState:
        terminated:
          exitCode: 12
```

</details>

Terminal help: startexam help T31

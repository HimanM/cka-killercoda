## m16 · Timed case 16

Save the previous logs of container app in shop/checkout to /tmp/previous.log. Identify the last termination reason, then find the Pod using the most CPU in shop.

The file check compares your saved output with the previous instance. Report measurements separately. Wait for checkout to restart. Its missing file is intentional. Inspect the previous log before any repair. The baseline Pod keeps a stable metrics target. If metrics are missing leave that check unscored.

Select **Check** after solving. For details run `verifyexam m16`. Read the prompt again with `cat ~/m16.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

See M14 for the prerequisites. Cases 12 and 14 use evidence in the playground. Use the manual key to score each case.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Identify the restarting container from its status. Read the previous instance quickly, then compare its last termination reason and exit code. Capture only the requested stream in the answer file.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl logs**. Choose [kubectl logs](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_logs/), then use Ctrl+F for `previous`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**16   Export the previous instance and read termination state**

```bash
kubectl -n shop logs checkout -c app --previous > /tmp/previous.log
wc -l /tmp/previous.log
tail -5 /tmp/previous.log
k -n shop describe pod checkout
kubectl -n shop top pods --sort-by=cpu --no-headers | head -1
```{{copy}}

The previous log file should contain only the requested stream. Read the actual reason and CPU leader from this run. If no prior container instance exists, report that limit. When metrics are unavailable, check the resource metrics API.

**Final self-check**

For each problem, compare the requested object, the effective field, the result on a live workload and the stated constraints. Recreate the weakest problem on a new host before moving on.

A correct command can still target the wrong namespace. Read the resource name, context and saved file path one last time before exiting the host.

**Find the failed container before reading previous logs**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
status:
  containerStatuses:
    - name: api
      restartCount: 4
      lastState:
        terminated:
          reason: Error
          exitCode: 1
```

</details>

Terminal help: `startexam help m16`

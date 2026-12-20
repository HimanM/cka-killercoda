## X4b · Retrieve the right log stream

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

B   Across all Pods with app=checkout, find which replica’s shipper reported a retry during the past ten minutes. Include source names and timestamps.

**Question**

Give the three kubectl logs flags for source labels, timestamps and the requested interval

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X4b.answer`

Select **Check** after solving. For details run `verifyexam X4b`. Read the prompt again with `cat ~/X4b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use --previous for the last terminated instance of one container in the same Pod. A replacement Pod from a rollout has a different history.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Identify the restarting container from its status. Read the previous instance quickly, then compare its last termination reason and exit code. Capture only the requested stream in the answer file.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl logs**. Choose [kubectl logs](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_logs/), then use Ctrl+F for `previous`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X4b.answer`

```plain
--prefix --timestamps --since=10m
```{{copy}}

**Answer B   Preserve provenance**

```bash
alias k=kubectl
k -n shop get pods -l app=checkout
k -n shop logs -l app=checkout -c shipper --since=10m \
  --timestamps --prefix --tail=-1 > /tmp/shipper.recent
grep -F 'retry' /tmp/shipper.recent
```{{copy}}

A selector can default to a short tail. Explicitly requesting the available lines prevents a busy replica’s relevant entry from disappearing behind later events.

**When the file contains no lines**

Inspect the container command and mounted volume. If the app writes only to a shared file and the sidecar streams it to standard output, use the sidecar for that file. W7 shows how to verify both mounts.

Use --previous for the last terminated instance of one container in the same Pod. A replacement Pod from a rollout has a different history.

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

Terminal help: `startexam help X4b`

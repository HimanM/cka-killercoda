## X4a · Retrieve the right log stream

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A   A Pod named checkout has app and shipper containers. Save only lines containing literal [fatal] from the previous app instance into /tmp/last-fatal.

**Question**

Give the log flag for the failed instance and the short grep flag for literal matching

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X4a.answer`

Select **Check** after solving. For details run `verifyexam X4a`. Read the prompt again with `cat ~/X4a.txt`. Verify runtime behavior separately.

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

Save this line in `~/X4a.answer`

```plain
--previous -F
```{{copy}}

**Answer A   Pin both the container and the instance**

```bash
alias k=kubectl
k -n shop get pod checkout -o wide
k -n shop logs checkout -c app --previous > /tmp/app.previous
grep -F '[fatal]' /tmp/app.previous > /tmp/last-fatal
wc -l /tmp/last-fatal
```{{copy}}

Use a fixed-string match because brackets have special meaning in a regular expression. If the previous instance is unavailable, check restart counts and the Pod UID before treating the result as an empty log.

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

Terminal help: `startexam help X4a`

## X14b · Localhost or the Pod network?

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

B   A newly added sidecar fails with address already in use even though each container has a different name. Both processes bind 0.0.0.0:8080.

**Question**

Can both processes independently bind that socket by default? Give yes/no and the conflicting port

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X14b.answer`

Select **Check** after solving. For details run `verifyexam X14b`. Read the prompt again with `cat ~/X14b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Changing only containerPort in YAML changes metadata. Confirm the process is actually configured to listen on the desired socket.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare loopback, Pod IP and Service access in order. Containers in one Pod share a network namespace. A loopback-only listener can answer locally while peers fail, and a second process cannot own the same socket.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `Pods working`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X14b.answer`

```plain
no 8080
```{{copy}}

**Answer B   Fix the conflicting sockets**

```bash
alias k=kubectl
k -n shop logs server -c sidecar --previous
k -n shop get pod server -o yaml
k -n shop get deploy web -o yaml
```{{copy}}

Assume web owns this Pod. Use the supported sidecar setting to move it to 9090, preserving the app port. Adjust any sidecar probe or metrics port and wait for the rollout. Recheck both containers’ logs and readiness.

Observation · Meaning  

Same Pod, two containers · The network namespace and available port space are shared.  

Different ordinary Pods · Each Pod can bind the same port on its own IP.  

Changing only containerPort in YAML changes metadata. Confirm the process is actually configured to listen on the desired socket.

**Compare the EndpointSlice backend port and readiness**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
ports:
  - port: 8080
    protocol: TCP
endpoints:
  - addresses: ["10.244.2.8"]
    conditions:
      ready: true
```

</details>

Terminal help: `startexam help X14b`

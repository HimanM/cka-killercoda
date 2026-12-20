## X14a · Localhost or the Pod network?

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A   A health request from the app container to 127.0.0.1:8080 succeeds. A different Pod cannot connect to the server’s Pod IP. A sidecar in the server Pod can use localhost. Find the first check.

**Question**

Which IPv4 bind address exposes the listener on all interfaces?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X14a.answer`

Select **Check** after solving. For details run `verifyexam X14a`. Read the prompt again with `cat ~/X14a.txt`. Verify runtime behavior separately.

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

Save this line in `~/X14a.answer`

```plain
0.0.0.0
```{{copy}}

**Answer A   Inspect the listener**

```bash
alias k=kubectl
k -n shop get pod server -o wide
k -n shop exec server -c app -- ss -lnt
k -n shop exec client -- wget -T 3 -O- http://10.244.2.9:8080/health
```{{copy}}

If ss is available and shows only 127.0.0.1:8080, the processes in the same Pod share that loopback interface. Update the workload’s documented bind setting to the intended Pod-facing address and roll it out. Test the new Pod IP from the original client.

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

Terminal help: `startexam help X14a`

## L13b · Missing agents and stalled initialization

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 20   /   Pod init-shop shows Init:0/1 and no application logs. Its initializer waits for db on the wrong port.

**Question**

Give the two-word kubectl operation for reading the initializer output

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L13b.answer`

Select **Check** after solving. For details run `verifyexam L13b`. Read the prompt again with `cat ~/L13b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check initContainerStatuses and logs for the first unmet prerequisite. Verify the dependency’s Service port from the client namespace. The main process cannot start until initialization succeeds.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug pods**. Choose [Debug Running Pods](https://kubernetes.io/docs/tasks/debug/debug-application/debug-running-pod/), then use Ctrl+F for `init`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L13b.answer`

```plain
kubectl logs
```{{copy}}

```bash
alias k=kubectl
k -n shop describe pod init-shop
k -n shop logs init-shop -c wait-db
k -n shop get svc db -o yaml
```{{copy}}

Check the initializer’s args against the Service port, DNS and egress. Correct the owning template so it checks the published port. An ordinary initializer must finish successfully before the application starts. Watch the new Pod advance to Ready.

A restartable init sidecar has different startup semantics. Read restartPolicy on that container before waiting for it to terminate.

</details>

Terminal help: `startexam help L13b`

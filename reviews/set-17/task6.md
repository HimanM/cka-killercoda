## L3b · A failed start and a failed pull

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 05   /   An update stalls before a container starts. Decide whether to repair an image tag or registry credentials.

**Question**

Which Pod section records registry pull failures before logs exist?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L3b.answer`

Select **Check** after solving. For details run `verifyexam L3b`. Read the prompt again with `cat ~/L3b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Use Events to distinguish image pull, scheduling, volume setup and probe failures. Each prevents readiness at a different stage. Check the next replacement Pod instead of relying on an old warning.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug pods**. Choose [Debug Pods](https://kubernetes.io/docs/tasks/debug/debug-application/debug-pods/), then use Ctrl+F for `Pending`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L3b.answer`

```plain
Events
```{{copy}}

```bash
alias k=kubectl
k -n shop describe pod web-abcde
k -n shop get deploy web -o wide
k -n shop get sa default -o yaml
```{{copy}}

Manifest unknown points to the tag or repository. For the supplied nginx correction run k -n shop set image deploy/web nginx=nginx:1.28. For unauthorized, confirm the requested pull Secret exists in shop and is referenced by the Pod template or its ServiceAccount. Verify a Pulled event.

Do not print registry credentials. A registry hostname lookup failure calls for a node resolver check before changing authentication.

</details>

Terminal help: `startexam help L3b`

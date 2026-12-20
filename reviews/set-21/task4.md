## L14b · Stale values after a rollout

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 22   /   The ConfigMap contains MODE=prod but the process still prints dev.

**Question**

Which two-word kubectl operation refreshes env-based configuration in Deployment Pods?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L14b.answer`

Select **Check** after solving. For details run `verifyexam L14b`. Read the prompt again with `cat ~/L14b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Trace the exact key into the container’s environment or mounted path. Existing process environments do not refresh after a ConfigMap edit. Check the value in the replacement container.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **configmaps**. Choose [Configure a Pod to Use a ConfigMap](https://kubernetes.io/docs/tasks/configure-pod-container/configure-pod-configmap/), then use Ctrl+F for `configMapKeyRef`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L14b.answer`

```plain
rollout restart
```{{copy}}

```bash
alias k=kubectl
k -n shop get cm mode -o yaml
k -n shop get deploy web -o yaml
k -n shop exec deploy/web -- printenv MODE
```{{copy}}

Find whether MODE came through env, a volume or subPath. Environment injection is fixed at start. Restart the Deployment when authorized and verify the new process value. Projected files can update later while subPath mounts do not follow changes.

An updated file can leave application behavior unchanged until the process reloads it. Verify the value that the application actually uses.

</details>

Terminal help: `startexam help L14b`

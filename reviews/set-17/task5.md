## L3a · A failed start and a failed pull

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 04   /   Pod checkout restarts every few seconds after a command edit. The current log is empty.

**Question**

Flag to read the preceding container instance

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L3a.answer`

Select **Check** after solving. For details run `verifyexam L3a`. Read the prompt again with `cat ~/L3a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Identify the restarting container from its status. Read the previous instance quickly, then compare its last termination reason and exit code. Capture only the requested stream in the answer file.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl logs**. Choose [kubectl logs](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_logs/), then use Ctrl+F for `previous`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L3a.answer`

```plain
--previous
```{{copy}}

```bash
alias k=kubectl
k -n shop logs checkout -c app --previous
k -n shop describe pod checkout
k -n shop get deploy checkout -o yaml
```{{copy}}

Compare lastState, exit code and the previous error. If the executable is valid but the path argument names the wrong config file, edit the Deployment’s args to match the mounted file. Check the new Pod’s Ready state and watch its restart count.

</details>

Terminal help: `startexam help L3a`

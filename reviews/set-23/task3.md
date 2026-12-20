## L20a · Sidecar paths and admission rules

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 34   /   A log reader is running but silent. The writer reports successful writes.

**Question**

Name the shared ephemeral volume type and the container field mapping paths

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L20a.answer`

Select **Check** after solving. For details run `verifyexam L20a`. Read the prompt again with `cat ~/L20a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare both mount names, directories and the filename the reader follows. Containers share a network namespace but have separate root filesystems. Matching volume mounts connect the writer and reader.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **sidecar containers**. Choose [Sidecar Containers](https://kubernetes.io/docs/concepts/workloads/pods/sidecar-containers/), then use Ctrl+F for `volumeMounts`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L20a.answer`

```plain
emptyDir volumeMounts
```{{copy}}

```bash
alias k=kubectl
k -n shop get pod logger -o yaml
k -n shop exec logger -c writer -- ls -l /var/log
k -n shop exec logger -c reader -- ls -l /logs
```{{copy}}

Compare volume names and filenames. Both containers need the same volume. Mount paths may differ. Point the reader at /logs/app.log if the writer appends to /var/log/app.log on that shared mount. Verify a fresh entry in reader logs.

</details>

Terminal help: `startexam help L20a`

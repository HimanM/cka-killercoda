## X21b · Update a key without exposing a Secret

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

B   Create a new Secret named invoice using the exact contents of /opt/lab/token as the key api-token. Prove the key exists without displaying the secret.

**Question**

Give the kubectl create secret file flag, including the explicit key and path

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X21b.answer`

Select **Check** after solving. For details run `verifyexam X21b`. Read the prompt again with `cat ~/X21b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Projected files update asynchronously. A subPath mount does not receive the usual projected volume updates. Recheck how the application reloads its configuration before declaring success.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the target key and Secret type without exposing data. A trailing newline changes the bytes. Reference the selected key and verify presence in the intended container.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **secrets**. Choose [Distribute Credentials Securely Using Secrets](https://kubernetes.io/docs/tasks/inject-data-application/distribute-credentials-secure/), then use Ctrl+F for `secretKeyRef`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X21b.answer`

```plain
--from-file=api-token=/opt/lab/token
```{{copy}}

**Answer B   Import from the file**

```bash
alias k=kubectl
k -n shop create secret generic invoice --from-file=api-token=/opt/lab/token
k -n shop describe secret invoice
wc -c /opt/lab/token
```{{copy}}

Compare the key name and byte count. If the file has a trailing newline, that newline is part of the value. Use W2 to reference a Secret by name and key in a Pod template.

Projected files update asynchronously. A subPath mount does not receive the usual projected volume updates. Recheck how the application reloads its configuration before declaring success.

**Reference a key without exposing its contents**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
env:
  - name: DB_PASSWORD
    valueFrom:
      secretKeyRef:
        name: login
        key: password
```

</details>

Terminal help: `startexam help X21b`

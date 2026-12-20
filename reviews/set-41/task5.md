## T18 · Read one failure at a time

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The front door is reachable, but the operator cannot list Pods. Determine which of these reports calls for a storage check, a credential repair or an RBAC change. Keep the same context throughout.

**Question**

Give HTTP status numbers for missing authentication and denied authorization, in order

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T18.answer`

Select **Check** after solving. For details run `verifyexam T18`. Read the prompt again with `cat ~/T18.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A connection refusal reaches no HTTP authorization decision. Start at T17 or T2. An authorization denial is already an HTTP response. Read the identity in it before changing certificates.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the current context and server before editing. Compare the same operation using a known-good client. If only one client fails, repair its local selection or identity and repeat the request as that user.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **configure access multiple clusters**. Choose [Configure Access to Multiple Clusters](https://kubernetes.io/docs/tasks/access-application-cluster/configure-access-multiple-clusters/), then use Ctrl+F for `current-context`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T18.answer`

```plain
401 403
```{{copy}}

**First capture three independent answers**

```bash
alias k=kubectl
k config current-context
k --request-timeout=5s get --raw='/readyz?verbose'
k auth whoami
k -n shop auth can-i list pods
k -n shop get pods
```{{copy}}

Access to health endpoints or self-reviews can itself be restricted. Compare the response to the exact requested operation. Use an authorized administrator connection for the component checks if required.

Observed response · Interpretation and repair  

readyz fails on etcd · The API responded. Inspect the etcd client endpoint and certificates in T19. Confirm the actual dependency failure before changing storage.  

401 Unauthorized · The server did not accept the presented credentials. Check the selected identity, credential source and expiry. Restore the intended credentials.  

403 Forbidden naming mira · Read the denied verb, group, resource and namespace. If mira should have access, repair the narrow binding in shop using A4.  

403 naming anonymous · Confirm the credential was sent and the request can authenticate. Granting permissions to an anonymous user can hide a missing client credential.  

**Follow the failed readiness check**

```bash
alias k=kubectl
k get --raw=/readyz/etcd
sudo crictl ps -a --name kube-apiserver
sudo crictl logs CONTAINER_ID 2>&1 | tail -40
```{{copy}}

Replace CONTAINER_ID with the most relevant container. The isolated test returned ok for the individual etcd check after recovery. Repeat the complete readyz request before testing the original Pod list again.

A connection refusal reaches no HTTP authorization decision. Start at T17 or T2. An authorization denial is already an HTTP response. Read the identity in it before changing certificates.

</details>

Terminal help: `startexam help T18`

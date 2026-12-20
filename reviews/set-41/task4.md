## T17 · Fix the client before touching the API

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

On a control-plane host, your assigned file lab.conf points to 127.0.0.1:18449 and fails. A trusted admin connection on this same host reaches 127.0.0.1:18443. Correct the stale endpoint only in lab.conf. Preserve its context, CA and user.

**Question**

Which kubectl global flag isolates the repair to the assigned client file?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T17.answer`

Select **Check** after solving. For details run `verifyexam T17`. Read the prompt again with `cat ~/T17.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

These are lab ports on one machine. The default secure API port is 6443. A remote client’s 127.0.0.1 points to itself. Never copy a control-plane loopback URL into a workstation configuration.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the current context and server before editing. Compare the same operation using a known-good client. If only one client fails, repair its local selection or identity and repeat the request as that user.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **configure access multiple clusters**. Choose [Configure Access to Multiple Clusters](https://kubernetes.io/docs/tasks/access-application-cluster/configure-access-multiple-clusters/), then use Ctrl+F for `current-context`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T17.answer`

```plain
--kubeconfig
```{{copy}}

**01   Reproduce with explicit file selection**

```bash
alias k=kubectl
k --kubeconfig=lab.conf config current-context
k --kubeconfig=lab.conf config view --minify
k --kubeconfig=lab.conf --request-timeout=3s get --raw=/readyz
k --kubeconfig=admin.conf get --raw=/readyz
```{{copy}}

The failing request returned connection refused. The second returned ok. The working file is for comparison only. Read the value of contexts[].context.cluster in lab.conf. In this case the cluster entry is incident. A context name can differ from the cluster name.

**02   Back up the affected file and change its server**

```bash
umask 077
cp -n lab.conf lab.conf.before
k --kubeconfig=lab.conf config set-cluster incident \
  --server=https://127.0.0.1:18443
k --kubeconfig=lab.conf config view --minify
k --kubeconfig=lab.conf get --raw=/readyz
k --kubeconfig=lab.conf auth whoami
```{{copy}}

Use a fresh backup path. The command merges the provided field into that cluster entry. Confirm that the context, CA location and user are unchanged. In the isolated exercise readiness returned ok and the client still authenticated as supervisor.

**If the result changes to a certificate error**

The listener now answers. Verify that its identity covers the chosen hostname or IP and that the existing CA is correct. An untrusted listener is a reason to recheck the endpoint.

These are lab ports on one machine. The default secure API port is 6443. A remote client’s 127.0.0.1 points to itself. Never copy a control-plane loopback URL into a workstation configuration.

</details>

Terminal help: `startexam help T17`

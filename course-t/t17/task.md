## T17 · Fix the client before touching the API

Native two-node lab. Use ~/lab.conf and the actual trusted API endpoint from /etc/kubernetes/admin.conf. Change only the assigned server. The displayed paper ports are examples.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T17`. Read the prompt again with `cat ~/T17.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare the API URLs before editing the client.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the current context and server before editing. Compare the same operation using a known-good client. If only one client fails, repair its local selection or identity and repeat the request as that user.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **configure access multiple clusters**. Choose [Configure Access to Multiple Clusters](https://kubernetes.io/docs/tasks/access-application-cluster/configure-access-multiple-clusters/), then use Ctrl+F for `current-context`.

**Worked solution**

```bash
kubectl config view --minify
kubectl --kubeconfig ~/lab.conf config view --minify
kubectl --kubeconfig ~/lab.conf config set-cluster CLUSTER --server=TRUSTED_URL
kubectl --kubeconfig ~/lab.conf get --raw=/readyz
```{{copy}}

Replace CLUSTER with the name in lab.conf and TRUSTED_URL with the working server URL. Keep the original CA and context.

</details>

Terminal help: `startexam help T17`

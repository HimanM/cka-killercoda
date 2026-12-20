## T18 · Read one failure at a time

Native two-node lab. The operator ServiceAccount in cka-proof can get individual Pods. Adjust only Role read to allow get and list on Pods in this namespace.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T18`. Read the prompt again with `cat ~/T18.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use an impersonated authorization check. Avoid cluster-wide grants.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the current context and server before editing. Compare the same operation using a known-good client. If only one client fails, repair its local selection or identity and repeat the request as that user.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **configure access multiple clusters**. Choose [Configure Access to Multiple Clusters](https://kubernetes.io/docs/tasks/access-application-cluster/configure-access-multiple-clusters/), then use Ctrl+F for `current-context`.

**Worked solution**

```bash
kubectl -n cka-proof get role read -o yaml
kubectl -n cka-proof edit role read
kubectl -n cka-proof auth can-i list pods --as=system:serviceaccount:cka-proof:operator
```{{copy}}

Use verbs [get, list] in the existing core pods rule. Keep the RoleBinding intact.

</details>

Terminal help: `startexam help T18`

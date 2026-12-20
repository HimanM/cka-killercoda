## X18a · Fix an Ingress class and a path

A   Two Ingress controllers are installed. A new object was admitted with no class and has no address. The task requires the public class. Preserve the existing host and backend.

Repair Ingress store in place for store.lab/api.

Select **Check** after solving. For details run `verifyexam X18a`. Read the prompt again with `cat ~/X18a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Prefix is element-wise matching. It does not strip /api from the forwarded request. Rewriting is a separate controller-specific operation in Ingress.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the class, Host header and path type before editing a backend. A default response means a listener answered. Test the requested path plus an adjacent path to detect an overly broad match.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **ingress**. Choose [Ingress](https://kubernetes.io/docs/concepts/services-networking/ingress/), then use Ctrl+F for `pathType`.

**Worked solution**

**Answer A   Confirm the class and set it explicitly**

```bash
alias k=kubectl
k get ingressclass -o wide
k get ingressclass public -o yaml
k -n shop describe ingress store
k -n shop patch ingress store --type=merge \
  -p '{"spec":{"ingressClassName":"public"}}'
k -n shop get ingress store -o wide
```{{copy}}

Verify the controller watches this class and namespace. Inspect events and actual frontend reachability. A populated address alone is insufficient.

</details>

Terminal help: `startexam help X18a`

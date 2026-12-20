## X18b · Fix an Ingress class and a path

### B   Ingress shop/store matches /api but misses /api/orders. Match child segments while keeping /apix outside the rule.

Preserve the class, host and backend. Only the routing definition is graded.

Select **Check** or run `verifyexam X18b`.

<details><summary>Tip</summary>

Prefix is element-wise matching. It does not strip /api from the forwarded request. Rewriting is a separate controller-specific operation in Ingress.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the class, Host header and path type before editing a backend. A default response means a listener answered. Test the requested path plus an adjacent path to detect an overly broad match.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **ingress**. Choose [Ingress](https://kubernetes.io/docs/concepts/services-networking/ingress/), then use Ctrl+F for `pathType`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Answer B   Preserve element boundaries**

```bash
alias k=kubectl
k -n shop edit ingress store
```{{copy}}

Set path to /api and pathType to Prefix under the correct host. Preserve all other rules. Check the stored rule.

```bash
k -n shop get ingress store -o yaml
```{{copy}}

The first two paths match the rule. The third falls outside it. No external listener is provided.

Prefix is element-wise matching. It does not strip /api from the forwarded request. Rewriting is a separate controller-specific operation in Ingress.

**Trace the Ingress path to a Service port**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
paths:
  - path: /api
    pathType: Prefix
    backend:
      service:
        name: api
        port:
          number: 80
```

</details>

Terminal help: `startexam help X18b`

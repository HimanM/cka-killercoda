## X18b · Fix an Ingress class and a path

B   Requests for /api succeed. Requests for /api/orders hit the default backend because the path uses Exact. Match child segments but leave /apix outside the rule.

Repair Ingress store in place for store.lab/api.

Select **Check** after solving. For details run `verifyexam X18b`. Read the prompt again with `cat ~/X18b.txt`. Verify runtime behavior separately.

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

Set path to /api and pathType to Prefix under the correct host. Preserve all other rules. For an HTTP listener at the example address compare the three paths.

```bash
curl -si -m 4 -H 'Host: store.lab' http://10.0.0.80/api
curl -si -m 4 -H 'Host: store.lab' http://10.0.0.80/api/orders
curl -si -m 4 -H 'Host: store.lab' http://10.0.0.80/apix
```{{copy}}

The first two should reach the selected backend. The third should reach a different rule or the default handler. Distinguish the backend by its body or logs. An app may return 404 after correct routing.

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

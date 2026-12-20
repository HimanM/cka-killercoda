## X18a · Fix an Ingress class and a path

### A   Ingress shop/store has been admitted but is missing its intended public class. Keep the existing host, path and backend.

Repair the Ingress in place. Only the routing definition is graded.

Select **Check** or run `verifyexam X18a`.

<details><summary>Tip</summary>

Check which class the Ingress selects. A controller can ignore a valid object.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the class, Host header and path type before editing a backend. A default response means a listener answered. Test the requested path plus an adjacent path to detect an overly broad match.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **ingress**. Choose [Ingress](https://kubernetes.io/docs/concepts/services-networking/ingress/), then use Ctrl+F for `pathType`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Answer A   Confirm the class and set it explicitly**

```bash
alias k=kubectl
k -n shop describe ingress store
k -n shop patch ingress store --type=merge \
  -p '{"spec":{"ingressClassName":"public"}}'
k -n shop get ingress store -o wide
```{{copy}}

Check the CLASS column for public. A running controller and an external address are outside this exercise.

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

Terminal help: `startexam help X18a`

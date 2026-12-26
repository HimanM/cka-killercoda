In namespace `shop`, repair Ingress `store` so host `store.lab` with path `/store` (`Prefix`) routes to Service `web` on port `80`, preserving the `other.lab` rule. Also repair the selector on Service `web` so it matches Pod `web`.

This is an Ingress and Service backend exercise; no external Ingress controller is assumed.

Select **Check** when finished.

<details><summary>Tip</summary>

Check both the routing rule and the backend endpoints.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the class, Host header and path type before editing a backend. A default response means a listener answered. Test the requested path plus an adjacent path to detect an overly broad match.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **ingress**. Choose [Ingress](https://kubernetes.io/docs/concepts/services-networking/ingress/), then use Ctrl+F for `pathType`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n shop edit ingress store
kubectl -n shop edit svc web
kubectl -n shop exec probe -- wget -O- http://web/
```{{copy}}

Change stores.lab to store.lab and /shop to /store. Set the web Service selector to app=web.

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

Terminal help: startexam help L31b

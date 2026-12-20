## L42b · Missing references and empty backends

Gateway 18   /   The name is now correct but web selects app=wrong. No healthy backend receives the request.

Repair cka-gw/web in place. Keep the existing route. Test a real response through the proxy. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L42b`. Read the prompt again with `cat ~/L42b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read Accepted separately from ResolvedRefs. A permitted route can still lack authorization to use a backend. Check the grant in the target namespace and restrict it to the required source kind and destination.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `HTTPRoute`. Check the installed version with kubectl explain.

[ReferenceGrant](https://gateway-api.sigs.k8s.io/reference/api-types/referencegrant/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n cka-gw edit svc web
```{{copy}}

Change spec.selector.app to web.

**Follow the parent listener and backend Service port**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  parentRefs:
    - name: edge
      sectionName: http
  rules:
    - backendRefs:
        - name: api
          port: 80
```

</details>

Terminal help: `startexam help L42b`

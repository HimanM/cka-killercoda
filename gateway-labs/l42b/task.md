## L42b · Missing references and empty backends

Gateway 18   /   The name is now correct but web selects app=wrong. No healthy backend receives the request.

Repair cka-gw/web in place. Keep the existing route. Test a real response through the proxy. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L42b`. Read the prompt again with `cat ~/L42b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n cka-gw edit svc web
```{{copy}}

Change spec.selector.app to web.

</details>

Terminal help: `startexam help L42b`

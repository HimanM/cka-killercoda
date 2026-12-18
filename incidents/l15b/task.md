## L15b · Find the failing virtual host

Repair 31   /   The Gateway serves a valid certificate for one site. A second hostname reports a mismatch.

Repair the certificate reference on the second HTTPS listener secure for store.lab. Use the supplied shop-tls Secret and preserve app.example.com. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L15b`. Read the prompt again with `cat ~/L15b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n cka-gw edit gateway edge
```{{copy}}

Change only secure.tls.certificateRefs[0].name to shop-tls.

</details>

Terminal help: `startexam help L15b`

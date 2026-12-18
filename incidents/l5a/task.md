## L5a · Namespace failure or DNS outage

Repair 08   /   A client in tools resolves api.shop but fails to resolve api. Clients in shop use api successfully.

In tools, fix Deployment probe-client HEALTH_URL to http://api.shop/ and confirm its logs show ok. Keep clients in their own namespaces.

Select **Check** after solving. For details run `verifyexam L5a`. Read the prompt again with `cat ~/L5a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A short Service name resolves in the local namespace.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n tools set env deploy/probe-client HEALTH_URL=http://api.shop/
kubectl -n tools logs deploy/probe-client
```{{copy}}

</details>

Terminal help: `startexam help L5a`

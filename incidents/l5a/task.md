## L5a · Namespace failure or DNS outage

Repair 08   /   A client in tools resolves api.shop but fails to resolve api. Clients in shop use api successfully.

In tools, fix Deployment probe-client HEALTH_URL to http://api.shop/ and confirm its logs show ok. Keep clients in their own namespaces.

Select **Check** after solving. For details run `verifyexam L5a`. Read the prompt again with `cat ~/L5a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A short Service name resolves in the local namespace.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the client search suffix and resolver address. Compare the short name with a fully qualified name from the same Pod, then repeat from another node. A scope-specific failure narrows the component to investigate.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **debugging DNS resolution**. Choose [Debugging DNS Resolution](https://kubernetes.io/docs/tasks/administer-cluster/dns-debugging-resolution/), then use Ctrl+F for `resolv.conf`.

**Worked solution**

```bash
kubectl -n tools set env deploy/probe-client HEALTH_URL=http://api.shop/
kubectl -n tools logs deploy/probe-client
```{{copy}}

</details>

Terminal help: `startexam help L5a`

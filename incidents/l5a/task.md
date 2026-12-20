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

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debugging DNS resolution**. Choose [Debugging DNS Resolution](https://kubernetes.io/docs/tasks/administer-cluster/dns-debugging-resolution/), then use Ctrl+F for `resolv.conf`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n tools set env deploy/probe-client HEALTH_URL=http://api.shop/
kubectl -n tools logs deploy/probe-client
```{{copy}}

**Check Pod DNS policy and the peer subdomain**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  dnsPolicy: ClusterFirst
  hostname: db-0
  subdomain: peers
```

</details>

Terminal help: `startexam help L5a`

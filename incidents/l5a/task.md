Deployment `probe-client` in namespace `tools` fails to reach Service `api` in namespace `shop` because its `HEALTH_URL` uses an unqualified name. Update `HEALTH_URL` on Deployment `probe-client` to `http://api.shop/` and confirm its logs report `ok`.

Keep all clients and backends in their existing namespaces (`tools` and `shop`).

Select **Check** when finished.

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

Terminal help: startexam help L5a

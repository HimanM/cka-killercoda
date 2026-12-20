## L38a · Migrate one path without losing the host

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 09   /   Migrate /app from an existing Ingress to edge. Preserve the old route while proving the replacement.

**Question**

Give the replacement route kind and the original path

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L38a.answer`

Select **Check** after solving. For details run `verifyexam L38a`. Read the prompt again with `cat ~/L38a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inventory the original host, path, TLS name and Service port. Send the same request through the new endpoint before removing the old entry. Preserve the hostname even when testing by IP.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Migrating from Ingress`. Check the installed version with kubectl explain.

[Migrating from Ingress](https://gateway-api.sigs.k8s.io/guides/getting-started/migrating-from-ingress/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L38a.answer`

```plain
HTTPRoute /app
```{{copy}}

```bash
alias k=kubectl
k -n cka-gw get ingress legacy -o yaml
k -n cka-gw get gateway edge -o yaml
k -n cka-gw describe httproute app-route
```{{copy}}

Map the host to hostnames, Prefix to PathPrefix, and the original Service name and published port to backendRefs. Bind to http as in G2. Check /app, /app/orders and /apple at the new address. Retain the old Ingress until the requested cutover.

</details>

Terminal help: `startexam help L38a`

## N10 · Migrate HTTPS without losing the host

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Move the Ingress from N7 to the shop Gateway in N8. Keep the path and certificate. Redirect HTTP clients to HTTPS. Preserve the original Ingress until both requests pass.

**Question**

TLS termination mode and Gateway API redirect filter

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N10.answer`

Select **Check** after solving. For details run `verifyexam N10`. Read the prompt again with `cat ~/N10.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the new proxy address. Check for 301 and the Location header, then verify the certificate and backend response. This rule redirects the whole host. Add a path match if only /api should redirect.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inventory the original host, path, TLS name and Service port. Send the same request through the new endpoint before removing the old entry. Preserve the hostname even when testing by IP.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Migrating from Ingress`. Check the installed version with kubectl explain.

[Migrating from Ingress](https://gateway-api.sigs.k8s.io/guides/getting-started/migrating-from-ingress/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/N10.answer`

```plain
Terminate RequestRedirect
```{{copy}}

**Add an HTTPS listener**

Append this item to spec.listeners. Keep the original HTTP listener. Update the store route’s sectionName to https so it forwards only secure requests.

**additional listener**

```yaml
- name: https
  protocol: HTTPS
  port: 443
  hostname: store.lab
  tls:
    mode: Terminate
    certificateRefs:
      - name: store-tls
```{{copy}}

**Give the HTTP listener its own redirect**

**redirect.yaml**

```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: redirect
  namespace: shop
spec:
  parentRefs:
    - name: edge
      sectionName: http
  hostnames:
    - store.lab
  rules:
    - filters:
        - type: RequestRedirect
          requestRedirect:
            scheme: https
            statusCode: 301
```{{copy}}

```bash
curl -sSI --resolve store.lab:80:10.0.0.40 http://store.lab/api/health
curl --cacert lab-ca.crt --resolve store.lab:443:10.0.0.40 \
  https://store.lab/api/health
```{{copy}}

Use the new proxy address. Check for 301 and the Location header, then verify the certificate and backend response. This rule redirects the whole host. Add a path match if only /api should redirect.

</details>

Terminal help: `startexam help N10`

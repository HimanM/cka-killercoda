**Written checkpoint.** No cluster resources are provisioned.

Migrate `app.example.com` path `/app` from an existing `Ingress` to `Gateway` `edge` in namespace `cka-gw` by terminating TLS on the `Gateway` listener using `Secret` `edge-tls`, while preserving Service `web` and the original `Ingress`.

### Question

TLS listener mode and secret reference array key

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/G5.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

Check the upstream log for `/app`. If the backend marker only covers `/`, also attach `web-route` to `https` to test it over HTTPS, while keeping an explicit HTTP route plan.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the HTTPS listener hostname, certificate reference and certificate SAN. Test with the correct SNI name and a trusted CA. A successful TLS handshake alone cannot prove the intended route matched.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Gateway`. Check the installed version with kubectl explain.

[TLS Configuration](https://gateway-api.sigs.k8s.io/guides/user-guides/tls/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/G5.answer`

```plain
Terminate certificateRefs
```{{copy}}

**01   Compare the old rule and certificate**

```bash
alias k=kubectl
k -n cka-gw get ingress legacy -o yaml
openssl x509 -in tls.crt -noout -dates -ext subjectAltName
k -n cka-gw create secret tls edge-tls --cert=tls.crt --key=tls.key
k -n cka-gw edit gateway edge
```{{copy}}

**append under spec.listeners**

```yaml
- name: https
  hostname: app.example.com
  protocol: HTTPS
  port: 443
  tls:
    mode: Terminate
    certificateRefs:
      - name: edge-tls
```{{copy}}

**02   Connect the route to the new listener**

Use a baseline `HTTPRoute` targeting `edge` as a starting point for `app-route`. Set sectionName to https. Match /app using PathPrefix and retain the original Service name and Service port. Leave the path unchanged unless the old configuration explicitly rewrote it.

**under spec.rules**

```yaml
- matches:
    - path: {type: PathPrefix, value: /app}
  backendRefs:
    - name: web
      port: 80
```{{copy}}

**03   Test the real TLS name**

```bash
alias k=kubectl
k -n cka-gw describe gateway edge
k -n envoy-gateway-system port-forward svc/PROXY 8443:443
```{{copy}}

In a second terminal use the certificate’s hostname for SNI and route selection.

```bash
curl --resolve app.example.com:8443:127.0.0.1 --cacert ca.crt \
  https://app.example.com:8443/app
```{{copy}}

Check the upstream log for /app. If the backend marker only covers `/`, also attach `web-route` to `https` to test it over HTTPS, while keeping an explicit HTTP route plan.

</details>

Terminal help: startexam help G5

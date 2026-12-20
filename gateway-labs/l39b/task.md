## L39b · Repair the parent and terminate TLS

Gateway 12   /   Add HTTPS for app.example.com with the supplied files. Use Secret edge-tls in the Gateway namespace.

Create Secret edge-tls in cka-gw from ~/tls.crt and ~/tls.key. Add HTTPS listener secure on 443 for app.example.com and attach shop. Keep HTTP. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L39b`. Read the prompt again with `cat ~/L39b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the HTTPS listener hostname, certificate reference and certificate SAN. Test with the correct SNI name and a trusted CA. A successful TLS handshake alone cannot prove the intended route matched.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Gateway`. Check the installed version with kubectl explain.

[TLS Configuration](https://gateway-api.sigs.k8s.io/guides/user-guides/tls/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n cka-gw create secret tls edge-tls --cert=$HOME/tls.crt --key=$HOME/tls.key
kubectl -n cka-gw edit gateway edge
kubectl -n cka-gw edit httproute shop
```{{copy}}

Add this listener. Remove sectionName from the existing parentRef so both listeners accept the route.

```yaml
- name: secure
  port: 443
  protocol: HTTPS
  hostname: app.example.com
  tls:
    mode: Terminate
    certificateRefs:
    - name: edge-tls
```{{copy}}

</details>

Terminal help: `startexam help L39b`

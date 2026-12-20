## N7 · Route an Ingress by host and path

### Route store.lab/api and its child paths to shop/api on Service port 80. Preserve the path. Use class public and TLS Secret store-tls.

Create Ingress shop/store. Only the routing definition is graded. A controller, class and certificate are not provisioned.

Select **Check** or run `verifyexam N7`.

<details><summary>Tip</summary>

Compare /api, /api/orders and /apix. The last path is a different segment. Keep the TLS Secret reference in the Ingress namespace.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the class, Host header and path type before editing a backend. A default response means a listener answered. Test the requested path plus an adjacent path to detect an overly broad match.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **ingress**. Choose [Ingress](https://kubernetes.io/docs/concepts/services-networking/ingress/), then use Ctrl+F for `pathType`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Check the supplied backend**

```bash
kubectl -n shop get svc api
kubectl -n shop get endpointslice -l kubernetes.io/service-name=api
```{{copy}}

**store.yaml**

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: store
  namespace: shop
spec:
  ingressClassName: public
  tls:
    - hosts:
        - store.lab
      secretName: store-tls
  rules:
    - host: store.lab
      http:
        paths:
          - path: /api
            pathType: Prefix
            backend:
              service:
                name: api
                port:
                  number: 80
```{{copy}}

```bash
kubectl apply -f store.yaml
kubectl -n shop describe ingress store
kubectl -n shop get ingress store -o yaml
```{{copy}}

An empty address is expected here. Prefix /api matches /api/health and excludes /apix. If the application serves only /health, preserving /api may give an application 404.

The TLS Secret lives in the Ingress namespace. --resolve preserves both SNI and the HTTP Host header. A Host header alone cannot select the right TLS certificate.

</details>

Terminal help: `startexam help N7`

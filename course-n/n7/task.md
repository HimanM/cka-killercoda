## N7 · Route an Ingress by host and path

Expose shop/api on Service port 80 at store.lab/api using the existing public IngressClass. Terminate HTTPS with the existing shop/store-tls Secret. Preserve the path.

Create Ingress store using the stated references. This is an object exercise. The controller and certificate are hypothetical.

Select **Check** after solving. For details run `verifyexam N7`. Read the prompt again with `cat ~/N7.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The TLS Secret lives in the Ingress namespace. --resolve preserves both SNI and the HTTP Host header. A Host header alone cannot select the right TLS certificate.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the class, Host header and path type before editing a backend. A default response means a listener answered. Test the requested path plus an adjacent path to detect an overly broad match.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **ingress**. Choose [Ingress](https://kubernetes.io/docs/concepts/services-networking/ingress/), then use Ctrl+F for `pathType`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Find the controller before creating a rule**

```bash
kubectl get ingressclass
kubectl -n shop get svc api
kubectl -n shop get secret store-tls -o custom-columns=TYPE:.type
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
curl --cacert lab-ca.crt --resolve store.lab:443:10.0.0.30 \
  https://store.lab/api/health
```{{copy}}

Substitute the actual controller address. Prefix /api matches /api/health and excludes /apix. If the application serves only /health, preserving /api may give an application 404.

The TLS Secret lives in the Ingress namespace. --resolve preserves both SNI and the HTTP Host header. A Host header alone cannot select the right TLS certificate.

</details>

Terminal help: `startexam help N7`

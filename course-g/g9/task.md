Migrate the existing HTTPS Ingress `shop` in namespace `shop-mig` to Gateway API using GatewayClass `cka-eg` and TLS Secret `shop-tls` while preserving the original Ingress.

- Create Gateway `shop-gateway` in namespace `shop-mig` using GatewayClass `cka-eg` with an HTTPS listener named `https` on port `443` for hostname `shop.example.com` terminating TLS with Secret `shop-tls`.
- Create HTTPRoute `shop-route` in namespace `shop-mig` attached to Gateway `shop-gateway` for hostname `shop.example.com`, routing paths `/` and `/api` (`Prefix`) to Service `web` on port `80`.
- Verify HTTPS responses through the Envoy Gateway proxy using the certificate at `~/shop-tls.crt`.

Select **Check** when finished.

<details><summary>Tip</summary>

Read `~/gateway.txt` for exact names. Preserve Ingress `shop` and test both `/` and `/api` against the Envoy proxy Service for `shop-gateway`.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Migrating an HTTPS Ingress requires mapping its TLS Secret and hostname to a Gateway HTTPS listener and its path rules to an HTTPRoute. Confirm Programmed, Accepted, and ResolvedRefs conditions on current generations and test live TLS traffic.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `HTTPRoute`. Check the installed version with kubectl explain.

[Migrating from Ingress](https://gateway-api.sigs.k8s.io/guides/getting-started/migrating-from-ingress/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Inspect the existing Ingress and GatewayClass**

```bash
cat ~/gateway.txt
kubectl -n shop-mig get ingress shop -o yaml
kubectl get gatewayclass cka-eg
```{{copy}}

**02   Create Gateway shop-gateway and HTTPRoute shop-route**

**gateway-migration.yaml**

```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: Gateway
metadata:
  name: shop-gateway
  namespace: shop-mig
spec:
  gatewayClassName: cka-eg
  listeners:
    - name: https
      protocol: HTTPS
      port: 443
      hostname: shop.example.com
      tls:
        mode: Terminate
        certificateRefs:
          - kind: Secret
            name: shop-tls
---
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: shop-route
  namespace: shop-mig
spec:
  parentRefs:
    - name: shop-gateway
      sectionName: https
  hostnames:
    - shop.example.com
  rules:
    - matches:
        - path:
            type: PathPrefix
            value: /
        - path:
            type: PathPrefix
            value: /api
      backendRefs:
        - name: web
          port: 80
```{{copy}}

```bash
kubectl apply -f gateway-migration.yaml
kubectl -n shop-mig wait gateway/shop-gateway --for=condition=Programmed --timeout=120s
kubectl -n shop-mig get httproute shop-route -o yaml
```{{copy}}

**03   Verify HTTPS through the Envoy proxy**

```bash
PROXY_SVC=$(kubectl -n envoy-gateway-system get svc -l gateway.envoyproxy.io/owning-gateway-namespace=shop-mig,gateway.envoyproxy.io/owning-gateway-name=shop-gateway -o jsonpath='{.items[0].metadata.name}')
kubectl -n envoy-gateway-system port-forward svc/"$PROXY_SVC" 18443:443 &
PF_PID=$!
sleep 2
curl -fsS --resolve shop.example.com:18443:127.0.0.1 --cacert ~/shop-tls.crt https://shop.example.com:18443/
curl -fsS --resolve shop.example.com:18443:127.0.0.1 --cacert ~/shop-tls.crt https://shop.example.com:18443/api
kill "$PF_PID"
```{{copy}}

</details>

Terminal help: startexam help G9

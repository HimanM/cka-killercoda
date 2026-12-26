Migrate the existing HTTPS Ingress `shop` in namespace `shop-mig` to Gateway API using GatewayClass `cka-eg` and TLS Secret `shop-tls` while preserving the original Ingress.

- Create Gateway `shop-gateway` in namespace `shop-mig` using GatewayClass `cka-eg` with an HTTPS listener named `https` on port `443` for hostname `shop.example.com` terminating TLS with Secret `shop-tls`.
- Create HTTPRoute `shop-route` in namespace `shop-mig` attached to Gateway `shop-gateway` for hostname `shop.example.com`, routing paths `/` and `/api` (`Prefix`) to Service `web` on port `80`.
- Verify HTTPS responses through the Envoy Gateway proxy using the certificate at `~/shop-tls.crt`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

In namespace `shop`, Certificate `site` is stored but Secret `site-tls` never appears. Diagnose Certificate `site` and update its `issuerRef` to the existing self-signed Issuer `local` until Secret `site-tls` is ready.

`cert-manager` is installed on this cluster; inspect Certificate `site` and Issuer resources in namespace `shop`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

## N7 · Route an Ingress by host and path

### Route store.lab/api and its child paths to shop/api on Service port 80. Preserve the path. Use class public and TLS Secret store-tls.

Create Ingress shop/store. Only the routing definition is graded. A controller, class and certificate are not provisioned.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

Create an `Ingress` named `store` in namespace `shop`:
- Set `ingressClassName` to `public`.
- Configure TLS for host `store.lab` using `Secret` `store-tls`.
- Route host `store.lab` path `/api` (`pathType: Prefix`) to Service `api` on port `80`.

Only the `Ingress` resource definition is graded; an Ingress controller, `IngressClass`, and TLS `Secret` are not provisioned in this lab.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

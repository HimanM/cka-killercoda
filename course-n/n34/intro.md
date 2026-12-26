In namespace `tls-lab`, Deployment `secure-site` mounts ConfigMap `secure-site-nginx` and TLS Secret `secure-site-tls`, and is exposed via ClusterIP Service `secure-site` on port `443`.

- Update ConfigMap `secure-site-nginx` so nginx accepts only `TLSv1.3` connections.
- Roll out Deployment `secure-site` so the running Pods use the updated TLS configuration.
- Add an entry to `/etc/hosts` mapping hostname `secure.lab` to the ClusterIP of Service `secure-site`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

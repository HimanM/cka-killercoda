Create Pod `shelf` in namespace `catalog` with label `app=books`, `hostname` `shelf`, and `subdomain` `peers`:
- Use container `nginx` with image `nginx:1.27` exposing container port `80` named `web`.
- Ensure `shelf.peers.catalog.svc.cluster.local` resolves to the Pod IP and the Pod is also backed by Service `books` in namespace `catalog`.

Services `books` and `peers` and Pod `probe` are already created in namespace `catalog`. Leave both Services unchanged.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

## N28 · Give the endpoint an individual name

### A client needs shelf.peers.catalog.svc.cluster.local to resolve to a Pod IP. The application should also be available via books.catalog. Keep the same backend and leave both Services unchanged.

Create Pod catalog/shelf with container nginx using nginx:1.27 and port web on 80. Both Services and a BusyBox probe are supplied in catalog.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

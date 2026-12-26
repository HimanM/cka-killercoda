In namespace `lookup`, Pod `client` times out when resolving Service `orders` by name:
- Restore name resolution for `orders.lookup.svc.cluster.local` and `kubernetes.default.svc.cluster.local` from `client`.
- Verify that an HTTP request from `client` to `orders.lookup.svc.cluster.local` returns `ok`.
- Keep Pod `client` and both Services intact.

Work only within namespace `lookup`; do not modify `kube-system`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

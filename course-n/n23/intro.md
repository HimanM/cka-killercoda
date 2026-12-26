In namespace `shop`, expose an external database at IP `192.0.2.40` using a selectorless Service and an `EndpointSlice`:
- Create Service `legacy-db` in namespace `shop` with no selector and port `db` on `TCP` `5432`.
- Create `EndpointSlice` `legacy-db-1` in namespace `shop` linked to Service `legacy-db` (`kubernetes.io/service-name: legacy-db`) with label `endpointslice.kubernetes.io/managed-by: lab.example.com`, `addressType: IPv4`, port `db` (`TCP` `5432`), and ready endpoint `192.0.2.40`.

The database IP is for configuration only; no live server listens at `192.0.2.40`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

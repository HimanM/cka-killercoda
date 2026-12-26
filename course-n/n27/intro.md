In namespace `catalog`, create two Services selecting `app=books`:
- Service `books` with a standard virtual IP (`ClusterIP`), port name `http`, port `80`, and `targetPort` `web`.
- Headless Service `peers` (`clusterIP: None`) for direct endpoint discovery, port name `http`, port `80`, and `targetPort` `web`.

Pod `probe` in namespace `tools` is provided for testing DNS lookups.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

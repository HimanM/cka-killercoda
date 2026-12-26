Service `catalog` in namespace `shop` targets named port `http`, while Pod `catalog` declares only port name `web` on `8080`. Repair the existing Service `catalog` to use named `targetPort` `web` and preserve port `80`.

Keep a named `targetPort` on Service `catalog` in namespace `shop` and test from Pod `probe` in namespace `tools`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

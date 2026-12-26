In namespace `tools`, Pod `probe` (label `role=client`) can resolve `api.shop`, but HTTP connections to Service `api` in namespace `shop` on TCP port `8080` time out. Update the egress NetworkPolicy in namespace `tools` to allow DNS (`UDP` and `TCP` port `53`) and HTTP to Pod `api` in namespace `shop` on TCP port `8080`, while denying direct HTTP to Pod `private` in namespace `shop`.

Edit NetworkPolicy rules in namespace `tools` only and preserve all existing NetworkPolicy objects in namespace `shop`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

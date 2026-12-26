In namespace `tools`, egress NetworkPolicy `out` permits Pod `probe` (label `role=client`) to reach Pod `api` in namespace `shop` on TCP port `8080`, but name lookups fail under default-deny NetworkPolicy `isolate`. Add DNS egress (`UDP` and `TCP` port `53`) in namespace `tools` while denying direct HTTP to Pod `private` in namespace `shop`.

Edit NetworkPolicy rules in namespace `tools` only and preserve all existing NetworkPolicy objects in namespace `shop`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

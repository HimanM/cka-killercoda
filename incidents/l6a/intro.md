Default-deny policies isolate namespaces `tools` and `shop`, preventing Pod `probe` (label `role=client`) in namespace `tools` from reaching Service `api` in namespace `shop` on TCP port `8080`. Configure NetworkPolicy rules in namespace `tools` only to allow DNS (`UDP` and `TCP` port `53`) and HTTP to Pod `api` in namespace `shop` on TCP port `8080`, while denying direct HTTP to Pod `private` in namespace `shop`.

Preserve isolation in namespace `tools` and leave all existing NetworkPolicy objects in namespace `shop` unchanged.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

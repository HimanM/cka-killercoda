Isolate ingress to Pods in namespace `shop` labeled `app=api`. Allow only Pods in namespace `tools` labeled `role=client` on TCP port `8080`, leaving egress and all other Pods unchanged. No earlier policy selects these servers.

Name the NetworkPolicy `allow-client` in namespace `shop`. Check `/health` on TCP port `8080` from Pods `good` and `wrong` in namespace `tools` and Pod `local` in namespace `shop` before and after isolating.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

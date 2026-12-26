Create two `NetworkPolicy` resources in namespace `shop`:
- `isolate-all`: select all Pods (`podSelector: {}`) and deny both `Ingress` and `Egress` by default.
- `worker-out`: select Pods with label `app=worker` and allow `Egress` on `TCP` port `443` to CIDR `203.0.113.0/24` excluding `203.0.113.128/25`.

Use the exact CIDR `203.0.113.0/24` and exception `203.0.113.128/25`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

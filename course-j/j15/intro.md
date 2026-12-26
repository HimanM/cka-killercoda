Client Pod `probe` (label `role=client`) in namespace `tools` times out reaching Service `api` in namespace `shop` (port `80`, backend port `8080`). Repair the `NetworkPolicy` configuration in namespace `tools` while preserving isolation:
- Allow `probe` (`role=client`) DNS queries on `UDP` and `TCP` port `53`.
- Allow HTTP traffic from `probe` to `api` Pods in namespace `shop` on `TCP` port `8080`.
- Deny direct HTTP traffic to Pod `private` in namespace `shop`.

Leave all existing `NetworkPolicy` objects in namespace `shop` unchanged, and verify connectivity from Pod `probe` in namespace `tools`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

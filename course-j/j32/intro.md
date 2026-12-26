Create `NetworkPolicy` `allow-client` in namespace `shop` targeting Pods with label `app=api`:
- Allow `Ingress` traffic on `TCP` port `8080` only from Pods with label `role=client` in namespace `tools`.
- Verify connectivity directly against the backend Pod IP from test Pods `good` and `wrong` in namespace `tools` and Pod `local` in namespace `shop`, then verify DNS and Service access from `good`.

Keep existing Pods and Services in namespaces `shop` and `tools` unchanged.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

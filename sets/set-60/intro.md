**N5 · Write a narrow ingress policy**

Create a `NetworkPolicy` named `allow-client` in namespace `shop`:
- Apply to Pods with label `app=api` in namespace `shop` (`policyTypes: ["Ingress"]`).
- Allow ingress on `TCP` port `8080` only from Pods with label `role=client` in namespace `tools`.
- Leave other Pods in namespace `shop` unaffected.

Verify connectivity from Pod `good` and Pod `wrong` in namespace `tools`, and from Pod `local` in namespace `shop`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

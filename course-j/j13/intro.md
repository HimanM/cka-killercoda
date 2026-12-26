In namespace `policytrial`, create `NetworkPolicy` `only-good` targeting Pods with label `app=server`:
- Allow `Ingress` traffic on `TCP` port `80` only from Pods in namespace `policytrial` with label `role=good`.
- Test direct Pod IP connectivity from client Pods `good` and `bad` without using DNS or a Service.

Keep existing Pods `server`, `good`, and `bad` in namespace `policytrial` intact.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

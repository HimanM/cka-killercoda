**B7 · Find the extra Cilium deny rule**

#### In namespace cilium-drill the standard ingress policy allows role=client to app=api on TCP 8080. The authorized client still fails. Remove only the obsolete Cilium deny object, preserve the Kubernetes policy and demonstrate that the wrong client remains blocked.

Requires CiliumNetworkPolicy v2 and a policy-enforcing Cilium installation. Use the regular CKA playground.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

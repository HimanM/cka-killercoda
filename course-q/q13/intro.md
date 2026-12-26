**Namespace:** `pathlab`

In namespace `pathlab`, create ingress-only NetworkPolicy `echo-in` selecting `app=echo` and allowing only Pods with `role=probe` in the same namespace on TCP port `80`. Use `matchLabels` and preserve NetworkPolicy `isolate`.

Keep both client Pods and NetworkPolicy `isolate` in namespace `pathlab`. DNS checks assume standard `kube-dns` labels and a policy-capable cluster.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

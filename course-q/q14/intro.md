**Namespace:** `pathlab`

In namespace `pathlab`, create egress-only NetworkPolicy `probe-out` for `role=probe` with one rule allowing `app=echo` in the same namespace on TCP port `80`. Keep NetworkPolicy `isolate`; DNS egress is configured in a separate task.

Keep both client Pods and NetworkPolicy `isolate` in namespace `pathlab`. DNS checks assume standard `kube-dns` labels and a policy-capable cluster.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

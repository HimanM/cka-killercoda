**Namespace:** `pathlab`

In NetworkPolicy `probe-out` in namespace `pathlab`, allow `role=probe` to reach only Pods labeled `k8s-app=kube-dns` in namespace `kube-system` on UDP and TCP port `53`. Use `matchLabels` in one combined peer, keep the `app=echo` TCP port `80` rule, and verify `probe` and `outsider`.

Keep both client Pods and NetworkPolicy `isolate` in namespace `pathlab`. DNS checks assume standard `kube-dns` labels and a policy-capable cluster.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

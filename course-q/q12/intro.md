**Namespace:** `pathlab`

In namespace `pathlab`, keep Service `entry` on TCP port `80` and set its numeric `targetPort` to `80`. Verify the endpoint port and inspect backend readiness.

Keep both client Pods and NetworkPolicy `isolate` in namespace `pathlab`. DNS checks assume standard `kube-dns` labels and a policy-capable cluster.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

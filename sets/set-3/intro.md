**q11 · Service traffic**

**Namespace:** `pathlab`

In namespace `pathlab`, preserve Service `entry` and its `clusterIP`. Change its selector to `app=echo` only and inspect the EndpointSlice; the numeric backend port is updated in a separate task.

Keep both client Pods and NetworkPolicy `isolate` in namespace `pathlab`. DNS checks assume standard `kube-dns` labels and a policy-capable cluster.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

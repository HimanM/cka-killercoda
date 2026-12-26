**B7 · Find the extra Cilium deny rule**

In namespace `cilium-drill`, NetworkPolicy `protect` permits Pods labeled `role=client` (`good`) to reach Pods labeled `app=api` (`api`) on TCP port `8080`, yet `good` still fails to connect. Delete only the conflicting CiliumNetworkPolicy `retired`, keep NetworkPolicy `protect` intact, and verify `good` succeeds while `bad` (`role=other`) remains blocked.

Requires `cilium.io/v2` `CiliumNetworkPolicy` enforcement in the cluster.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

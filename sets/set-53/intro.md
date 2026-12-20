**D6 · Hard Pod anti-affinity**

#### Create two replicas of a payments app in shop. Never place two payments Pods on the same host, even when that leaves a replica Pending. Assume one hostname label per physical worker.

Use Deployment payments and app=payments with hostname topology.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

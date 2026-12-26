**D6 · Hard Pod anti-affinity**

Create Deployment `payments` in namespace `shop` with `2` replicas labeled `app=payments`. Use required Pod anti-affinity on `kubernetes.io/hostname` so two `payments` Pods never share a host, even if a replica stays `Pending`.

Use Deployment `payments`, label `app=payments`, and topology key `kubernetes.io/hostname`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

**q6 · Application repair**

**Namespace:** `repair`

Repair Service `front` in namespace `repair` in place. Keep its original `clusterIP` and type `ClusterIP`, select only `app=web`, and forward TCP port `80` to numeric `targetPort` `80`. Test with a client Pod.

Keep the original Deployment `web` and client Pods in namespace `repair`. Verify the intended behavior in addition to the object.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

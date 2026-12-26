Deployment `front` in namespace `shop` has `2` replicas and a hard Pod anti-affinity rule that stalls scheduling when only one worker is available. Update `front` to prefer spreading `app=front` Pods across `kubernetes.io/hostname` while keeping both replicas running if only one worker is available. Preserve the original image and Deployment selector.

Edit Deployment `front` in namespace `shop`, replacing its required anti-affinity rule with a preferred rule on `app=front` using `kubernetes.io/hostname`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

**Namespace:** `release-lab`

Save an `autoscaling/v2` HorizontalPodAutoscaler for Deployment `beacon` in namespace `release-lab` as `/tmp/beacon-hpa.yaml`. Name it `beacon`, use `2` to `7` replicas, `65%` average CPU utilization, and scale-down stabilization `120` seconds. Validate without installing, and explain the missing CPU request.

Work from `~/cka-mock/release` using the starter chart there. Use a fresh playground for a new attempt.

Work in directory `~/cka-mock/release`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

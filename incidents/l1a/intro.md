Deployment `web` in namespace `shop` has `3` desired replicas, each requesting `900m` CPU, and cannot create Pods under ResourceQuota `budget` (`2100m` total CPU requests). Adjust the CPU request per replica on Deployment `web` to the largest equal integer number of millicores that allows all `3` replicas to fit.

Keep ResourceQuota `budget` at `2100m` in namespace `shop` and verify all `3` replicas become `Ready`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

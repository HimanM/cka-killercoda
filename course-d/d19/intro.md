## D19 · Balance four replicas across two hosts

### In placement, activate four replicas of reader. Use a hard hostname spread with maximum skew 1 and matchLabels app=reader. Preserve the prepared toleration and both node taints. Verify a 2 plus 2 distribution.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

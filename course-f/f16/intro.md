Examine live Pod CPU metrics in namespace `perf-lab`.

- Filter Pods in namespace `perf-lab` using label selector `app`=`worker`.
- Identify the Pod with the highest CPU utilization among those matching Pods.
- Write only that Pod's name to `~/top-worker.txt` and leave all Pods in namespace `perf-lab` untouched.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

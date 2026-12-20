## L1a · Why the new replicas cannot fit

### Repair 01   /   Three copies need 900m each. A worker has 3900m allocatable and 1800m requested by other workloads. The dashboard shows 40% idle CPU. Can all three fit?

Adapted lab. This cluster uses a 2100m namespace CPU quota to model the worker budget. Reduce each of three shop/web requests to the largest equal number of millicores that fits. Keep the quota. Actual scheduling depends on the worker CPU.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

## L19a · Drain blocked and high priority waiting

### Repair 27   /   A drain reports a disruption budget violation. Two of three desired replicas are Ready and minAvailable is two.

In shop recover the unhealthy Deployment spare. Keep the three replicas across both workloads and the original PDB protecting app=web. A disruption must become possible. Do not drain the host.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

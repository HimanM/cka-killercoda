## L12a · Unknown targets and an idle queue

### Repair 18   /   The HPA target is unknown even though top shows CPU use. A sidecar was added in the latest deployment.

Set a 50m CPU request on the proxy sidecar of shop/web. Preserve the app request and the CPU HPA. This exercise checks requests, even on a host without Metrics Server.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

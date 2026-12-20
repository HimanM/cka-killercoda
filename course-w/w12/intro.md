## W12 · A native sidecar that lets a Job finish

### Create Job shop/audit-run. The task container must write complete to /out/log and exit successfully. A native sidecar named reader must start first and stream that log without preventing Job completion.

Use busybox:1.36 for both containers. Mount the shared emptyDir reports at /out. Do not restart the main task on failure.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

Repair `~/queue.yaml` and deploy Deployment `queue` in namespace `dispatch`:
- Create namespace `dispatch` if it does not exist.
- Preserve Deployment name `queue`, labels, and container name `web`.
- Set the image to `nginx:1.27`, resource requests to `50m` CPU and `64Mi` memory, and resource limits to `100m` CPU and `128Mi` memory.
- Leave the corrected `~/queue.yaml` file in place and ensure Deployment `queue` is rolled out.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

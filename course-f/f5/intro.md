In namespace `shop`, prepare manifests for a two-replica Deployment named `api` (image `nginx:1.27`, port `80`), a Service named `front-api` exposing `api` on port `80`, and a HorizontalPodAutoscaler targeting `api` at `65%` CPU utilization with `2` to `8` replicas. Save the manifests without creating the Service or HorizontalPodAutoscaler in the cluster.

Save the manifests in your home directory as `~/api.yaml`, `~/svc.yaml`, and `~/cpu.yaml`. Keep Deployment `api` running with `2` replicas.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

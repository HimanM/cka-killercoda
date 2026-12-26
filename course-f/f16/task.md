Examine live Pod CPU metrics in namespace `perf-lab`.

- Filter Pods in namespace `perf-lab` using label selector `app`=`worker`.
- Identify the Pod with the highest CPU utilization among those matching Pods.
- Write only that Pod's name to `~/top-worker.txt` and leave all Pods in namespace `perf-lab` untouched.

Select **Check** when finished.

<details><summary>Tip</summary>

Combine `-l app=worker` with `--sort-by=cpu` in `kubectl top pods` so unrelated high-CPU Pods with other labels are excluded.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

The kubectl top pod command queries the Metrics API and supports label selectors and --sort-by=cpu so you can isolate a target workload group before ranking live resource consumption.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl top pod**. Choose [kubectl top pod](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_top/kubectl_top_pod/), then use Ctrl+F for `--sort-by`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Query and sort filtered Pod CPU metrics**

```bash
kubectl -n perf-lab get pods --show-labels
kubectl -n perf-lab top pods -l app=worker --sort-by=cpu
kubectl -n perf-lab top pods -l app=worker --sort-by=cpu --no-headers | head -1 | awk '{print $1}' > ~/top-worker.txt
cat ~/top-worker.txt
```{{copy}}

Filtering with `-l app=worker` excludes `noise-burner` (`app=noise`), leaving `worker-b` as the highest-CPU matching Pod.

**Sample PodMetrics object**

```yaml
apiVersion: metrics.k8s.io/v1beta1
kind: PodMetrics
metadata:
  name: worker-b
  namespace: perf-lab
containers:
  - name: app
    usage:
      cpu: 198m
      memory: 1Mi
```{{copy}}

</details>

Terminal help: startexam help F16

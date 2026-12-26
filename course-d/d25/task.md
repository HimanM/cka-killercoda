Deployment `wordpress` in namespace `sizing` runs `3` replicas on a worker node without resource requests or limits.

- Scale Deployment `wordpress` in namespace `sizing` to `0`.
- Inspect the target worker node's allocatable CPU and memory, reserving approximately `15%` to `20%` for node and system overhead.
- Configure identical CPU and memory `requests` and `limits` evenly across `3` Pods on both init container `fetch-assets` and main container `web`.
- Scale Deployment `wordpress` back to `3` `Ready` replicas.

Select **Check** when finished.

<details><summary>Tip</summary>

Scale to zero first so existing Pods do not block capacity math, and compute requests/limits from the worker's allocatable CPU and memory.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect node allocatable CPU and memory rather than raw capacity, reserve node overhead, and size sequential init containers and main containers evenly across replicas to avoid unschedulable Pods.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **resource management pods containers**. Choose [Resource Management for Pods and Containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/), then use Ctrl+F for `allocatable`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Scale down and inspect worker allocatable capacity**

```bash
kubectl -n sizing scale deployment wordpress --replicas=0
kubectl get nodes
kubectl describe node node01 | sed -n '/Allocatable:/,/Allocated resources:/p'
```{{copy}}

Reserve roughly 15% to 20% of the worker's allocatable CPU and memory for system and node overhead, then divide the remaining budget by `3` replicas. Because init containers run sequentially before the main container, setting identical `requests` and `limits` on both `fetch-assets` and `web` keeps each Pod's effective footprint equal to a single container's allocation (for example `530m` CPU and `512Mi` memory on a 2-vCPU, 2GiB worker).

**02   Set identical requests and limits on both containers**

**sizing-patch.yaml**

```yaml
spec:
  template:
    spec:
      initContainers:
        - name: fetch-assets
          image: busybox:1.36
          command: [sh, -c, echo ready]
          resources:
            requests: {cpu: 530m, memory: 512Mi}
            limits: {cpu: 530m, memory: 512Mi}
      containers:
        - name: web
          image: nginx:1.27
          resources:
            requests: {cpu: 530m, memory: 512Mi}
            limits: {cpu: 530m, memory: 512Mi}
```{{copy}}

```bash
kubectl -n sizing patch deployment wordpress --patch-file sizing-patch.yaml
kubectl -n sizing scale deployment wordpress --replicas=3
kubectl -n sizing rollout status deployment/wordpress
```{{copy}}

</details>

Terminal help: startexam help D25

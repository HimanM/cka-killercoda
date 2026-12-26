Prepare the worker node for maintenance without disrupting workload availability.

- Cordon and drain the worker node while keeping DaemonSet Pods intact and allowing `emptyDir` data deletion.
- Ensure both replicas of Deployment `checkout` in namespace `maintenance` are running and `Ready` on `controlplane`.
- Leave the worker node cordoned.

Select **Check** when finished.

<details><summary>Tip</summary>

Inspect which node runs `checkout` first, then drain that worker with flags to ignore DaemonSets and allow `emptyDir` eviction.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Draining marks a node unschedulable and evicts eligible Pods; workloads using emptyDir or DaemonSets require explicit flags so eviction proceeds cleanly without leaving DaemonSets broken.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **safely drain a node**. Choose [Safely Drain a Node](https://kubernetes.io/docs/tasks/administer-cluster/safely-drain-node/), then use Ctrl+F for `--ignore-daemonsets`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Inspect nodes and current Pod placement**

```bash
kubectl get nodes
kubectl -n maintenance get deploy checkout
kubectl -n maintenance get pods -l app=checkout -o wide
```{{copy}}

Identify the worker node running both `checkout` replicas.

**02   Cordon and drain the worker node**

```bash
kubectl cordon node01
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data
kubectl -n maintenance rollout status deploy/checkout
kubectl -n maintenance get pods -l app=checkout -o wide
kubectl get nodes
```{{copy}}

Replace `node01` with the actual worker node name if different. The existing toleration on `checkout` allows both replicas to reschedule onto `controlplane` while the worker remains `SchedulingDisabled`.

**Deployment toleration and emptyDir excerpt**

```yaml
spec:
  terminationGracePeriodSeconds: 1
  tolerations:
    - key: node-role.kubernetes.io/control-plane
      operator: Exists
      effect: NoSchedule
  volumes:
    - name: scratch
      emptyDir: {}
```{{copy}}

</details>

Terminal help: startexam help A39

Deployment `inference` in namespace `gpu-lab` has `2` replicas stuck `Pending`. The worker node provides the required hardware.

- Resolve the scheduling failure without editing Deployment `inference`.
- Ensure both replicas run `Ready` on the worker node.

Select **Check** when finished.

<details><summary>Tip</summary>

Inspect the Pending Pod template and events first, then check node labels without changing the Deployment.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

FailedScheduling events showing node affinity or nodeSelector mismatches mean no Ready node satisfies every required label. Compare the Pod template labels against node labels before deciding whether to label a node.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **assigning pods to nodes**. Choose [Assigning Pods to Nodes](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/), then use Ctrl+F for `nodeSelector`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Inspect Pod scheduling requirements and node labels**

```bash
kubectl -n gpu-lab describe pods -l app=inference
kubectl -n gpu-lab get deploy inference -o yaml
kubectl get nodes --show-labels
```{{copy}}

The Deployment requires `nodeSelector: hardware=gpu`, which is missing from the worker node.

**Relevant Deployment Pod template selector**

```yaml
spec:
  nodeSelector:
    hardware: gpu
```{{copy}}

**02   Label the worker node and verify both replicas start**

```bash
WORKER=$(kubectl get nodes --no-headers -l '!node-role.kubernetes.io/control-plane' -o custom-columns=NAME:.metadata.name | head -n1)
kubectl label node "$WORKER" hardware=gpu
kubectl -n gpu-lab rollout status deploy/inference
kubectl -n gpu-lab get pods -o wide
```{{copy}}

</details>

Terminal help: startexam help T38

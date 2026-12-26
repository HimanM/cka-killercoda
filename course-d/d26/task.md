- Taint the Ready worker node with `workload=gpu:NoSchedule`.
- Create Pod `gpu-worker` in namespace `dedicated` with container `gpu-worker` using image `nginx:1.27`.
- Add an `Equal` toleration for `workload=gpu:NoSchedule` and a `nodeSelector` matching the worker node's `kubernetes.io/hostname` label.
- Verify that Pod `gpu-worker` runs `Ready` on that worker node.

Select **Check** when finished.

<details><summary>Tip</summary>

Read the worker node's actual kubernetes.io/hostname label value before writing the Pod manifest so the nodeSelector and toleration both match.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Match the taint key, value, and effect with an Equal toleration while pairing it with a worker nodeSelector so the scheduler binds the Pod specifically to the tainted worker rather than another node.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **taints and tolerations**. Choose [Taints and Tolerations](https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/), then use Ctrl+F for `toleration`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Inspect the worker label and taint the worker node**

```bash
kubectl get nodes -L kubernetes.io/hostname
kubectl taint node node01 workload=gpu:NoSchedule
```{{copy}}

**02   Create Pod gpu-worker with matching toleration and nodeSelector**

**gpu-worker.yaml**

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: gpu-worker
  namespace: dedicated
spec:
  nodeSelector:
    kubernetes.io/hostname: node01
  tolerations:
    - key: workload
      operator: Equal
      value: gpu
      effect: NoSchedule
  containers:
    - name: gpu-worker
      image: nginx:1.27
```{{copy}}

```bash
kubectl apply -f gpu-worker.yaml
kubectl -n dedicated wait pod/gpu-worker --for=condition=Ready --timeout=120s
kubectl -n dedicated get pod gpu-worker -o wide
```{{copy}}

</details>

Terminal help: startexam help D26

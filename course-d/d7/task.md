Deployment `front` in namespace `shop` has `2` replicas and a hard Pod anti-affinity rule that stalls scheduling when only one worker is available. Update `front` to prefer spreading `app=front` Pods across `kubernetes.io/hostname` while keeping both replicas running if only one worker is available. Preserve the original image and Deployment selector.

Edit Deployment `front` in namespace `shop`, replacing its required anti-affinity rule with a preferred rule on `app=front` using `kubernetes.io/hostname`.

Select **Check** when finished.

<details><summary>Tip</summary>

Increasing maxSurge alone cannot create another hostname. Check old and new ReplicaSets together before treating every Pending rollout as a capacity problem.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check whether sharing a host is permitted when capacity is scarce. A preferred rule changes the score without eliminating the last candidate. Verify the weight on the template even if the final distribution looks uneven.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **assigning pods to nodes**. Choose [Assigning Pods to Nodes](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/), then use Ctrl+F for `preferredDuringSchedulingIgnoredDuringExecution`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Edit the Pod template**

Run kubectl -n shop edit deploy front. Under spec.template.spec.affinity use the following podAntiAffinity field. Remove a conflicting required rule only if this workload is supposed to allow co-location.

**affinity fragment**

```yaml
podAntiAffinity:
  preferredDuringSchedulingIgnoredDuringExecution:
    - weight: 100
      podAffinityTerm:
        labelSelector:
          matchLabels:
            app: front
        topologyKey: kubernetes.io/hostname
```{{copy}}

**Compare the shapes carefully**

A hard Pod anti-affinity list item holds labelSelector and topologyKey directly. A preferred item wraps the term inside podAffinityTerm and adds weight at the same level. Preferred node affinity uses a different wrapper named preference.

```bash
kubectl -n shop rollout status deploy/front --timeout=120s
kubectl -n shop get pods -l app=front -o wide
kubectl -n shop get deploy front -o yaml
```{{copy}}

**Worked rollout failure**

Consider two workers and two existing replicas with required hostname anti-affinity. With maxUnavailable=0, a surge replica cannot start on either host, yet neither old replica can leave. A third eligible worker preserves availability. If permitted to drop to one ready replica, use a controlled rollout budget such as the following.

**Deployment spec fragment**

```yaml
strategy:
  type: RollingUpdate
  rollingUpdate:
    maxUnavailable: 1
    maxSurge: 0
```{{copy}}

Increasing maxSurge alone cannot create another hostname. Check old and new ReplicaSets together before treating every Pending rollout as a capacity problem.

</details>

Terminal help: startexam help D7

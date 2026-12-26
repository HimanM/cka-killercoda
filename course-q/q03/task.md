**Namespace:** `place`

Give Deployment `front` in namespace `place` a preferred Pod anti-affinity term of weight `100` against `app=front` in its own namespace using `kubernetes.io/hostname` topology. Retain `2` replicas and allow them to share one worker node.

Use Deployment Pod templates in namespace `place`. Wait for Pod `cache` to be scheduled before starting. Do not change nodes.

Select **Check** when finished.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with `verifyexam cka-mock 1` and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check whether sharing a host is permitted when capacity is scarce. A preferred rule changes the score without eliminating the last candidate. Verify the weight on the template even if the final distribution looks uneven.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **assigning pods to nodes**. Choose [Assigning Pods to Nodes](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/), then use Ctrl+F for `preferredDuringSchedulingIgnoredDuringExecution`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Define the preference

Save the following as front-rules.yaml. The two fields align under the Pod spec. To practice separately, apply only the affinity portion first. Then add topologySpreadConstraints and reapply the patch.

**front-rules.yaml**

```yaml
spec:
  template:
    spec:
      affinity:
        podAntiAffinity:
          preferredDuringSchedulingIgnoredDuringExecution:
            - weight: 100
              podAffinityTerm:
                labelSelector:
                  matchLabels:
                    app: front
                topologyKey: kubernetes.io/hostname
      topologySpreadConstraints:
        - maxSkew: 1
          topologyKey: kubernetes.io/hostname
          whenUnsatisfiable: ScheduleAnyway
          labelSelector:
            matchLabels:
              app: front
```{{copy}}

Apply both constraints and verify

```bash
kubectl -n place patch deployment front --type=merge \
  --patch-file front-rules.yaml
kubectl -n place rollout status deploy/front --timeout=120s
kubectl -n place get deploy front -o yaml
kubectl -n place get pods -l app=front -o wide
```{{copy}}

Both rules contribute to scoring. The preferred anti-affinity term discourages other matching Pods on a host. The topology rule favors a better balance. Neither makes a second hostname mandatory. On a one-worker cluster, both Pods may be Ready on the same host.

> **Tip** JSON merge patch replaces an entire array. These Deployments start without custom placement lists. On an existing configuration, preserve unrelated terms when adding a new one.

</details>

Terminal help: startexam help q3

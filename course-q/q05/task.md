## q5 · Placement

Add a hostname topology spread constraint to front with maxSkew 1, ScheduleAnyway and matchLabels app=front. Preserve the earlier anti-affinity when doing the whole set.

Use Deployment Pod templates. Wait for cache to be scheduled before Q1. Do not change nodes.

Select **Check** after solving. For details run `verifyexam q5`. Read the prompt again with `cat ~/q5.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with verifyexam cka-mock 1. See K17 for the answer key and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Count matching Pods by topology value, including eligible empty domains. Compare the candidate count with the global minimum. A hard rule rejects excess skew while ScheduleAnyway only changes ranking.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **pod topology spread constraints**. Choose [Pod Topology Spread Constraints](https://kubernetes.io/docs/concepts/scheduling-eviction/topology-spread-constraints/), then use Ctrl+F for `maxSkew`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Answer A3   Define the preference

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

Answer A5   Apply both constraints and verify

```bash
kubectl -n place patch deployment front --type=merge \
  --patch-file front-rules.yaml
kubectl -n place rollout status deploy/front --timeout=120s
kubectl -n place get deploy front -o yaml
kubectl -n place get pods -l app=front -o wide
```{{copy}}

Both rules contribute to scoring. The preferred anti-affinity term discourages other matching Pods on a host. The topology rule favors a better balance. Neither makes a second hostname mandatory. On a one-worker cluster, both Pods may be Ready on the same host.

> **Tip** JSON merge patch replaces an entire array. These Deployments start without custom placement lists. On an existing configuration, preserve unrelated terms when adding a new one.


# K6 · Answer A4 and the placement scorecard

</details>

Terminal help: `startexam help q5`

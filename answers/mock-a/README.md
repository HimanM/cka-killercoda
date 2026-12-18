# K4 · Answers A1 and A2  /  follow the cache

## Answer A1   Read the label, then merge a selector

Read the cache Pod’s node, then find that node’s hostname label. In the editor place nodeSelector under spec.template.spec. Replace worker01 with the label value you found.

```bash
k -n place get pod cache -o wide
k get nodes -L kubernetes.io/hostname
k -n place edit deploy index
```

**insert under spec.template.spec**

```yaml
nodeSelector:
  kubernetes.io/hostname: worker01
```

Confirm the assigned node with k -n place get pods -o wide after the rollout.

## Answer A2   Match the cache dynamically

Save this merge patch as near.yaml. This is a patch file. Its root is the Deployment spec wrapper, so the Pod rule belongs under template.spec.

**near.yaml**

```yaml
spec:
  template:
    spec:
      affinity:
        podAffinity:
          requiredDuringSchedulingIgnoredDuringExecution:
            - labelSelector:
                matchLabels:
                  role: cache
              topologyKey: kubernetes.io/hostname
```

```bash
kubectl -n place patch deploy near --type=merge --patch-file near.yaml
kubectl -n place rollout status deploy/near --timeout=90s
kubectl -n place get pods -o wide
```

> **Tip** A1 keeps the chosen hostname if the cache later moves. A2 evaluates the cache location when a new near Pod is scheduled. Existing near Pods do not automatically follow a moving cache.


# K5 · Answers A3 and A5  /  two soft rules

## Answer A3   Define the preference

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
```

## Answer A5   Apply both constraints and verify

```bash
kubectl -n place patch deployment front --type=merge \
  --patch-file front-rules.yaml
kubectl -n place rollout status deploy/front --timeout=120s
kubectl -n place get deploy front -o yaml
kubectl -n place get pods -l app=front -o wide
```

Both rules contribute to scoring. The preferred anti-affinity term discourages other matching Pods on a host. The topology rule favors a better balance. Neither makes a second hostname mandatory. On a one-worker cluster, both Pods may be Ready on the same host.

> **Tip** JSON merge patch replaces an entire array. These Deployments start without custom placement lists. On an existing configuration, preserve unrelated terms when adding a new one.


# K6 · Answer A4 and the placement scorecard

## Answer A4   Add one specific toleration

**batch-patch.yaml**

```yaml
spec:
  template:
    spec:
      tolerations:
        - key: dedicated
          operator: Equal
          value: batch
          effect: NoSchedule
```

```bash
kubectl -n place patch deploy batch --type=merge \
  --patch-file batch-patch.yaml
kubectl -n place get deploy batch -o yaml
kubectl -n place get deployments
kubectl -n place get pods -o wide
```

The task requests permission to run on a tainted node. Creating a new taint would affect other workloads and make the exercise less portable. A toleration can be valid even when there is no current taint.

## Manual marking guide

| One point per object | One point per explanation or live check |
| --- | --- |
| A1   Correct hostname | The selected label belongs to the cache’s current host. Check the index Pod’s assigned node. |
| A2   Required affinity | The near Pod and cache share the same hostname. The selector matches the cache Pod’s label. |
| A3   Preferred separation | The weight is 100 and there is no required anti-affinity term. Two replicas remain desired. |
| A4   Exact toleration | The value, operator and effect match. No new node taint was introduced. |
| A5   Soft spread | The spread rule is a sibling of affinity and the earlier preference survived. |

```bash
k -n place get deploy index near front batch -o yaml
```

> **Tip** Give one point per correct object setting and one per live check or explanation. Compare the Pods with the templates after each rollout.

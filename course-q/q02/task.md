**Namespace:** `place`

Give Deployment `near` in namespace `place` required Pod affinity for `role=cache` in its own namespace using `matchLabels` and `kubernetes.io/hostname` topology. Do not hard-code a node.

Use Deployment Pod templates in namespace `place`. Wait for Pod `cache` to be scheduled before starting. Do not change nodes.

Select **Check** when finished.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with `verifyexam cka-mock 1` and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Find the resident dependency and its labels before writing the rule. The selector matches a Pod. topologyKey then maps its assigned node into a domain. Compare both Pod placements after rollout.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **assigning pods to nodes**. Choose [Assigning Pods to Nodes](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/), then use Ctrl+F for `podAffinity`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Match the cache dynamically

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
```{{copy}}

```bash
kubectl -n place patch deploy near --type=merge --patch-file near.yaml
kubectl -n place rollout status deploy/near --timeout=90s
kubectl -n place get pods -o wide
```{{copy}}

> **Tip** A static `nodeSelector` keeps the chosen hostname if `cache` later moves. Required Pod affinity evaluates the `cache` location when a new `near` Pod is scheduled. Existing near Pods do not automatically follow a moving cache.

</details>

Terminal help: startexam help q2

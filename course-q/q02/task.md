## q2 · Placement

Give Deployment near required Pod affinity for role=cache in its own namespace, using matchLabels and hostname topology. Do not hard-code a node.

Use Deployment Pod templates. Wait for cache to be scheduled before Q1. Do not change nodes.

Select **Check** after solving. For details run `verifyexam q2`. Read the prompt again with `cat ~/q2.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with verifyexam cka-mock 1. See K17 for the answer key and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Find the resident dependency and its labels before writing the rule. The selector matches a Pod. topologyKey then maps its assigned node into a domain. Compare both Pod placements after rollout.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **assigning pods to nodes**. Choose [Assigning Pods to Nodes](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/), then use Ctrl+F for `podAffinity`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Answer A2   Match the cache dynamically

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

> **Tip** A1 keeps the chosen hostname if the cache later moves. A2 evaluates the cache location when a new near Pod is scheduled. Existing near Pods do not automatically follow a moving cache.


# K5 · Answers A3 and A5  /  two soft rules

</details>

Terminal help: `startexam help q2`

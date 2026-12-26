Deployment `reader` in namespace `placement` cannot schedule. Update it to require placement on the same host (`kubernetes.io/hostname`) as a Pod labeled `role=cache` in namespace `placement` using `matchLabels`.
- Preserve the replica count of `reader` and leave the existing `cache` Pod intact.
- Do not hard-code a node name or modify any node.

Select **Check** when finished.

<details><summary>Tip</summary>

Check which labels are on Pods and which are on nodes. A node’s name alone cannot tell you which selector failed.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Find the resident dependency and its labels before writing the rule. The selector matches a Pod. topologyKey then maps its assigned node into a domain. Compare both Pod placements after rollout.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **assigning pods to nodes**. Choose [Assigning Pods to Nodes](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/), then use Ctrl+F for `podAffinity`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Read the placement evidence**

```bash
kubectl -n placement get pods -o wide --show-labels
kubectl -n placement describe pods -l app=reader
kubectl -n placement get deploy reader -o yaml
kubectl get nodes -L kubernetes.io/hostname
```{{copy}}

FailedScheduling points at Pod affinity. The current selector looks for role=old and matches no resident Pod. The cache is already assigned, so its hostname domain can support the reader.

**02   Edit the controller and check actual placement**

```bash
kubectl -n placement edit deploy reader
```{{copy}}

**Replace affinity under spec.template.spec**

```yaml
affinity:
  podAffinity:
    requiredDuringSchedulingIgnoredDuringExecution:
      - labelSelector:
          matchLabels:
            role: cache
        topologyKey: kubernetes.io/hostname
```{{copy}}

```bash
kubectl -n placement rollout status deploy/reader
kubectl -n placement get pods -o wide
```{{copy}}

Compare the NODE column. Both Pods should share a host. This rule is evaluated at scheduling time. A later move of the cache does not automatically evict the reader.

</details>

Terminal help: startexam help D18

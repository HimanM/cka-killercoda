Place Deployment `search` in namespace `shop` only on nodes labeled `disk=ssd`. Prefer spreading replicas across different hostnames while keeping all replicas schedulable when only one SSD node remains.

Use `nodeSelector` and preferred `kubernetes.io/hostname` pod anti-affinity for `app=search` in namespace `shop`. Real SSD labels are optional.

Select **Check** when finished.

<details><summary>Tip</summary>

FailedCreate means admission can block the Pod before scheduling begins. No node label can correct a security admission rejection.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Evaluate each selector term separately. Terms are alternatives, expressions within one term are cumulative. Required rules filter candidates while preferred weights rank the survivors.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **assigning pods to nodes**. Choose [Assigning Pods to Nodes](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/), then use Ctrl+F for `node affinity`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Combine a hard filter and a preference**

```bash
alias k=kubectl
k get nodes -L disk,kubernetes.io/hostname
k -n shop get pods -l app=search --show-labels
k -n shop edit deploy search
```{{copy}}

**insert under spec.template.spec**

```yaml
nodeSelector:
  disk: ssd
affinity:
  podAntiAffinity:
    preferredDuringSchedulingIgnoredDuringExecution:
      - weight: 100
        podAffinityTerm:
          topologyKey: kubernetes.io/hostname
          labelSelector:
            matchLabels:
              app: search
```{{copy}}

```bash
alias k=kubectl
k -n shop rollout status deploy/search
k -n shop get pods -l app=search -o wide
```{{copy}}

Only SSD nodes are eligible. The 100 weight gives the preference high importance. It cannot create another node.

</details>

Terminal help: startexam help X24a

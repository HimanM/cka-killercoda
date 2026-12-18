## X24a · Place replicas without violating admission

A   Place shop/search on disk=ssd nodes only. Prefer different hosts for its replicas. Keep all replicas schedulable when only one SSD node remains.

Use nodeSelector and preferred hostname anti-affinity for app=search. Real SSD labels are optional.

Select **Check** after solving. For details run `verifyexam X24a`. Read the prompt again with `cat ~/X24a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

FailedCreate means admission can block the Pod before scheduling begins. No node label can correct a security admission rejection.

</details>

<details><summary>Solution and commands</summary>

**Answer A   Combine a hard filter and a preference**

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

Terminal help: `startexam help X24a`

## q1 · Placement

Find the node running Pod cache and its hostname label. Add a nodeSelector for that hostname to Deployment index. Do not set nodeName or edit nodes.

Use Deployment Pod templates. Wait for cache to be scheduled before Q1. Do not change nodes.

Select **Check** after solving. For details run `verifyexam q1`. Read the prompt again with `cat ~/q1.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with verifyexam cka-mock 1. See K17 for the answer key and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

Answer A1   Read the label, then merge a selector

Read the cache Pod’s node, then find that node’s hostname label. In the editor place nodeSelector under spec.template.spec. Replace worker01 with the label value you found.

```bash
alias k=kubectl
k -n place get pod cache -o wide
k get nodes -L kubernetes.io/hostname
k -n place edit deploy index
```{{copy}}

**insert under spec.template.spec**

```yaml
nodeSelector:
  kubernetes.io/hostname: worker01
```{{copy}}

Confirm the assigned node with k -n place get pods -o wide after the rollout.

</details>

Terminal help: `startexam help q1`

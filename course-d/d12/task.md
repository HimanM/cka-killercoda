## D12 · LimitRange, quota and failed admission

A namespace must default new containers to a 100m CPU request and 256Mi memory limit. Cap total CPU requests at two cores and total Pods at 12. Explain why a Deployment can be created while its Pods are rejected.

Create container-defaults and team-cap in dev.

Select **Check** after solving. For details run `verifyexam D12`. Read the prompt again with `cat ~/D12.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A LimitRange sets per-object defaults or constraints. A ResourceQuota counts aggregate usage. Updating defaults does not rewrite existing Pods.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Trace Deployment to ReplicaSet events. FailedCreate indicates admission stopped creation before scheduling. Compare required fields and namespace usage with quota hard limits before changing node capacity.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **resource quotas**. Choose [Resource Quotas](https://kubernetes.io/docs/concepts/policy/resource-quotas/), then use Ctrl+F for `quota`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**admission.yaml**

```yaml
apiVersion: v1
kind: LimitRange
metadata:
  name: container-defaults
  namespace: dev
spec:
  limits:
    - type: Container
      defaultRequest:
        cpu: 100m
        memory: 64Mi
      default:
        cpu: 500m
        memory: 256Mi
---
apiVersion: v1
kind: ResourceQuota
metadata:
  name: team-cap
  namespace: dev
spec:
  hard:
    requests.cpu: "2"
    pods: "12"
```{{copy}}

**Inspect what admission actually creates**

This sample also sets an explicit 64Mi memory request and 500m CPU limit as lab defaults. Omit extra settings when a task specifies only two fields. After applying the policy, request a server dry run to see defaulting on a Pod.

```bash
kubectl -n dev run probe --image=nginx:1.27 --dry-run=server -o yaml
kubectl -n dev describe resourcequota team-cap
kubectl -n dev describe rs
kubectl -n dev get limitrange -o yaml
```{{copy}}

If current requests total 1950m, the new 100m request produces 2050m and exceeds the budget. Look for FailedCreate on the ReplicaSet. A rejected Pod has no scheduling event because it never reached the scheduler.

A LimitRange sets per-object defaults or constraints. A ResourceQuota counts aggregate usage. Updating defaults does not rewrite existing Pods.

</details>

Terminal help: `startexam help D12`

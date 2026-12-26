Configure admission controls in namespace `dev`:
- Create LimitRange `container-defaults` setting default container requests to `100m` CPU and `64Mi` memory, and default container limits to `500m` CPU and `256Mi` memory.
- Create ResourceQuota `team-cap` capping total CPU requests at `2` and total Pods at `12`.

Create `container-defaults` and `team-cap` in namespace `dev`.

Select **Check** when finished.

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

Terminal help: startexam help D12

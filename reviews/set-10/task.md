## D9 · Topology spread and skew arithmetic

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Place five frontend replicas across two eligible zones with a maximum skew of one. Prevent placement that would exceed the limit. Existing matching counts are east=2 and west=1.

**Question**

Under strict skew one, which zone can accept the next Pod? Give zone and final counts after five, east first

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/D9.answer`

Select **Check** after solving. For details run `verifyexam D9`. Read the prompt again with `cat ~/D9.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

ScheduleAnyway favors reduced skew but allows imbalanced placement. Multiple constraints all apply. A strict per-host anti-affinity rule caps replicas at one per host, whereas spread can allow several.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Count matching Pods by topology value, including eligible empty domains. Compare the candidate count with the global minimum. A hard rule rejects excess skew while ScheduleAnyway only changes ranking.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **pod topology spread constraints**. Choose [Pod Topology Spread Constraints](https://kubernetes.io/docs/concepts/scheduling-eviction/topology-spread-constraints/), then use Ctrl+F for `maxSkew`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/D9.answer`

```plain
west 3 2
```{{copy}}

**Use the incoming workload’s labels**

Place this field under spec.template.spec and ensure template labels include app=front. Inspect the actual zone labels and available workers before applying.

**spread fragment**

```yaml
topologySpreadConstraints:
  - maxSkew: 1
    topologyKey: topology.kubernetes.io/zone
    whenUnsatisfiable: DoNotSchedule
    labelSelector:
      matchLabels:
        app: front
```{{copy}}

**Calculate the next legal placement**

Candidate placement · Result for two eligible zones  

Fourth Pod in east · 3 to 1. The difference is 2. The strict constraint rejects this choice.  

Fourth Pod in west · 2 to 2. This is permitted.  

Fifth Pod after 2 to 2 · 3 to 2 or 2 to 3. Both satisfy maxSkew=1.  

Only one eligible zone · With default minimum domains, a missing second zone does not by itself enforce a two-zone minimum.  

When the exercise requires at least two eligible domains for normal spreading, set minDomains to 2 with DoNotSchedule. With fewer eligible domains Kubernetes uses zero as the global minimum. This can leave additional replicas Pending.

**Check counts**

```bash
kubectl get nodes -L topology.kubernetes.io/zone
kubectl -n shop get pods -l app=front -o wide
kubectl -n shop get deploy front -o yaml
```{{copy}}

ScheduleAnyway favors reduced skew but allows imbalanced placement. Multiple constraints all apply. A strict per-host anti-affinity rule caps replicas at one per host, whereas spread can allow several.

</details>

Terminal help: `startexam help D9`

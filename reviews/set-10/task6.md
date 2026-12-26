**Written checkpoint.** No cluster resources are provisioned.

One `index` replica runs in zone `east`, while a second stays `Pending` even though two approved workers are `Ready`. Preserve `maxSkew` `1` across at least `2` zones (`minDomains` `2`). Worker `three` in zone `west` has just been approved and is missing its `approved=yes` label. Identify the global minimum count when only one zone is eligible and the newly approved node name.

### Question

Give the global minimum with only one eligible zone and the newly approved node name

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/D16.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

A zone label describes physical topology. Preserve that fact. Without authorization to change eligibility, report the missing domain and request an approved worker there.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

List domains after applying affinity and taint inclusion policies. When eligible domains fall below minDomains the global minimum becomes zero. Recalculate before relaxing a hard limit.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **pod topology spread constraints**. Choose [Pod Topology Spread Constraints](https://kubernetes.io/docs/concepts/scheduling-eviction/topology-spread-constraints/), then use Ctrl+F for `minDomains`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/D16.answer`

```plain
0 three
```{{copy}}

**01   Count eligible values of the topology key**

```bash
alias k=kubectl
k get nodes -L approved,topology.kubernetes.io/zone
k -n spread get pods -l app=index -o wide
k -n spread describe pod index-2
```{{copy}}

Both one and two have approved=yes and zone east. Worker three has zone west but lacks the approval label. The Pod template requires the following settings.

**Pod spec fragment**

```yaml
nodeSelector:
  approved: "yes"
topologySpreadConstraints:
  - maxSkew: 1
    minDomains: 2
    topologyKey: topology.kubernetes.io/zone
    whenUnsatisfiable: DoNotSchedule
    labelSelector:
      matchLabels:
        app: index
```{{copy}}

**02   Calculate the proposed skew**

The hard selector leaves one eligible zone. Because one is less than minDomains, the scheduler uses zero as the global minimum. Placing the first matching Pod in east makes the difference 1 − 0 = 1. Placing the next there gives 2 − 0 = 2. Only the first placement meets the limit.

**03   Restore an eligible second zone**

```bash
alias k=kubectl
k label node three approved=yes
k -n spread get pod index-2 -o wide
k -n spread get pods -l app=index -o wide
```{{copy}}

After the label was applied, the pending Pod bound to three. East and west then had one matching Pod each. The scheduler retried the original Pod automatically.

A zone label describes physical topology. Preserve that fact. Without authorization to change eligibility, report the missing domain and request an approved worker there.

</details>

Terminal help: startexam help D16

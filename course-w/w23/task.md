## W23 · One replica still serves the old release

In studio, complete the staged ledger rollout. Both existing ordinals must run TRACK=blue. Keep two replicas, the original StatefulSet and automatic rolling updates for all ordinals. Do not directly delete the Pods.

Select **Check** after solving. For details run `verifyexam W23`. Read the prompt again with `cat ~/W23.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A Ready Pod can belong to a previous revision. Compare revision labels and ordinals before looking at the image registry.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the revision label of each ordinal with updateRevision. A partition protects lower ordinals even when the template changed. Confirm every intended ordinal received the new value.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **StatefulSets**. Choose [StatefulSets](https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/), then use Ctrl+F for `partition`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Identify which revision each ordinal runs**

```bash
kubectl -n studio get pods -L controller-revision-hash
kubectl -n studio get sts ledger -o yaml
kubectl -n studio exec ledger-1 -- printenv TRACK
kubectl -n studio exec ledger-0 -- printenv TRACK
```{{copy}}

The template already contains blue. The newer revision is on ordinal 1. The command for ordinal 0 exits unsuccessfully because its environment lacks TRACK. Check updateStrategy. A partition of 1 updates only ordinals greater than or equal to 1.

**02   Finish the rollout**

```bash
kubectl -n studio edit sts ledger
```{{copy}}

In spec.updateStrategy.rollingUpdate set partition to 0. Leave type as RollingUpdate. This makes the older ordinal eligible for replacement without changing the Service or recreating the controller.

```bash
kubectl -n studio rollout status sts/ledger --timeout=120s
kubectl -n studio get pods -L controller-revision-hash
kubectl -n studio exec ledger-0 -- printenv TRACK
kubectl -n studio exec ledger-1 -- printenv TRACK
```{{copy}}

Both values must now be blue. Compare currentRevision and updateRevision on the StatefulSet if the rollout still waits.

**Identify the StatefulSet peer Service and rollout boundary**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  serviceName: peers
  replicas: 3
  updateStrategy:
    type: RollingUpdate
    rollingUpdate:
      partition: 2
```

</details>

Terminal help: `startexam help W23`

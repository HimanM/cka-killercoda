## D19 · Balance four replicas across two hosts

In placement, activate four replicas of reader. Use a hard hostname spread with maximum skew 1 and matchLabels app=reader. Preserve the prepared toleration and both node taints. Verify a 2 plus 2 distribution.

Select **Check** after solving. For details run `verifyexam D19`. Read the prompt again with `cat ~/D19.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect the labels used for counting. One eligible domain can hide a broken placement rule if you only check the total Ready count.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Count matching Pods by topology value, including eligible empty domains. Compare the candidate count with the global minimum. A hard rule rejects excess skew while ScheduleAnyway only changes ranking.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **pod topology spread constraints**. Choose [Pod Topology Spread Constraints](https://kubernetes.io/docs/concepts/scheduling-eviction/topology-spread-constraints/), then use Ctrl+F for `maxSkew`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Confirm the available domains**

```bash
kubectl get nodes -L kubernetes.io/hostname
kubectl -n placement get deploy reader -o yaml
```{{copy}}

Two distinct hostname values give two domains. This exercise permits both nodes through a prepared toleration. The Deployment starts at zero. Add the rule before creating Pods because the scheduler does not move existing replicas solely to rebalance.

**02   Make the rule a scheduling requirement**

```bash
kubectl -n placement edit deploy reader
```{{copy}}

**Add under spec.template.spec, beside tolerations**

```yaml
topologySpreadConstraints:
  - maxSkew: 1
    topologyKey: kubernetes.io/hostname
    whenUnsatisfiable: DoNotSchedule
    labelSelector:
      matchLabels:
        app: reader
```{{copy}}

```bash
kubectl -n placement scale deploy reader --replicas=4
kubectl -n placement rollout status deploy/reader
kubectl -n placement get pods -l app=reader -o wide
```{{copy}}

Four matching Pods on two eligible hosts can split 2 and 2. A 3 and 1 split gives skew 2. If a replica stays Pending, inspect the event and the host resources before weakening the rule.

</details>

Terminal help: `startexam help D19`

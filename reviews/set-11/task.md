## D17 · The tainted zone still counts

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Two workers in east and one in west match pool=general. The west worker is reserved for data jobs. A second ledger replica cannot use west and cannot fit in east. Keep the reservation and distribute only across usable zones.

**Question**

Give the topology spread field and value that exclude untolerated taints

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/D17.answer`

Select **Check** after solving. For details run `verifyexam D17`. Read the prompt again with `cat ~/D17.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Honor changes the set of counted domains. It grants no toleration. If two zones are mandatory, the correct repair is additional eligible capacity. Compare D16.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

List domains after applying affinity and taint inclusion policies. When eligible domains fall below minDomains the global minimum becomes zero. Recalculate before relaxing a hard limit.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **pod topology spread constraints**. Choose [Pod Topology Spread Constraints](https://kubernetes.io/docs/concepts/scheduling-eviction/topology-spread-constraints/), then use Ctrl+F for `minDomains`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/D17.answer`

```plain
nodeTaintsPolicy Honor
```{{copy}}

**01   Explain the two rejection reasons**

```bash
alias k=kubectl
k get nodes -L pool,topology.kubernetes.io/zone
k describe node three
k -n spread describe pod ledger-two
k -n spread get pod ledger-one -o wide
```{{copy}}

The node event for three reports an untolerated reserved=data:NoSchedule taint. The east workers fail the hard spread constraint. With the default Ignore for nodeTaintsPolicy, west still contributes an empty domain to the skew calculation.

Proposed second replica · How the scheduler counts  

Ignore, placed in east · East would have two and west zero. Skew two exceeds maxSkew one.  

Ignore, placed in west · The count would balance, but the separate taint check rejects the worker.  

Honor, placed in east · West is excluded from the calculation. East is the only eligible domain. There is no minDomains requirement here.  

**02   Make the counting rule explicit**

In the owning template retain the selector and add nodeTaintsPolicy at the same level as maxSkew. The standalone lab compares ledger-two with a separate candidate named ledger-honor.

**Pod spec fragment**

```yaml
topologySpreadConstraints:
  - topologyKey: topology.kubernetes.io/zone
    maxSkew: 1
    whenUnsatisfiable: DoNotSchedule
    nodeTaintsPolicy: Honor
    labelSelector:
      matchLabels:
        app: ledger
```{{copy}}

```bash
alias k=kubectl
k explain pod.spec.topologySpreadConstraints.nodeTaintsPolicy
k -n spread get pods -l app=ledger -o wide
```{{copy}}

The candidate with Honor bound to worker two. The data reservation remained in place.

Honor changes the set of counted domains. It grants no toleration. If two zones are mandatory, the correct repair is additional eligible capacity. Compare D16.

</details>

Terminal help: `startexam help D17`

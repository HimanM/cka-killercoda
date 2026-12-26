**Written checkpoint.** No cluster resources are provisioned.

Pod `api-near` requires co-location on the same hostname as a Pod labeled `app=batch`. The matching `batch` Pod runs on node `three`, which carries taint `team=etl:NoSchedule`. Identify the taint to tolerate and the exact toleration operator required.

### Question

Give the one taint to tolerate and the precise toleration operator

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/D14.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

The scheduler assigned api-near to three after the patch. The batch Pod without the toleration stayed unassigned. The previously bound red-3 also stayed on three because NoSchedule does not evict existing Pods.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare key, value and effect with the taint on an otherwise eligible node. A toleration removes one exclusion but does not select the host or supply resources. Check the next scheduling event.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **taints tolerations**. Choose [Taints and Tolerations](https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/), then use Ctrl+F for `NoSchedule`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/D14.answer`

```plain
team=etl:NoSchedule Equal
```{{copy}}

**01   Explain the event**

```bash
alias k=kubectl
k -n lab6 get pods -l app=batch -o wide
k -n lab6 describe pod api-near
k describe node three
k -n lab6 get pod api-near -o yaml
```{{copy}}

The scheduler reported one node with an untolerated taint and two failing required Pod affinity. Check which batch Pods already have nodes. An unassigned matching Pod cannot supply a hostname.

**02   Fast answer with the editor**

```bash
alias k=kubectl
k -n lab6 edit pod api-near
```{{copy}}

Append this list item to the existing spec.tolerations list. Preserve every current entry. The example is an addition to a standalone Pod. For a Deployment edit the owning Pod template instead.

**one additional toleration**

```yaml
- key: team
  operator: Equal
  value: etl
  effect: NoSchedule
```{{copy}}

**03   Alternative for an existing list**

Use only one method. This patch appends to the list without replacing the defaults. Inspect the live object first because a missing array requires creation before an append.

```bash
alias k=kubectl
k -n lab6 patch pod api-near --type=json -p='[
  {"op":"add","path":"/spec/tolerations/-","value":{
    "key":"team","operator":"Equal","value":"etl","effect":"NoSchedule"}}
]'
k -n lab6 get pods -o wide
```{{copy}}

The scheduler assigned api-near to three after the patch. The batch Pod without the toleration stayed unassigned. The previously bound red-3 also stayed on three because NoSchedule does not evict existing Pods.

</details>

Terminal help: startexam help D14

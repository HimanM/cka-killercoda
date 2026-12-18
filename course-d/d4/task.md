## D4 · Preferred affinity and operators

Keep a Deployment on Linux nodes. Prefer zone east with weight 80 and SSD nodes with weight 20. Never make either preference mandatory.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Name the required node label for Linux and the preferred node affinity field

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/D4.answer`

Select **Check** after solving. For details run `verifyexam D4`. Read the prompt again with `cat ~/D4.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

IgnoredDuringExecution means a node label change alone does not cause the scheduler to move an already running Pod. Check newly scheduled replicas when testing a placement change.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/D4.answer`

```plain
kubernetes.io/os preferredDuringSchedulingIgnoredDuringExecution
```{{copy}}

**Merge into spec.template.spec**

**placement fragment**

```yaml
nodeSelector:
  kubernetes.io/os: linux
affinity:
  nodeAffinity:
    preferredDuringSchedulingIgnoredDuringExecution:
      - weight: 80
        preference:
          matchExpressions:
            - key: topology.kubernetes.io/zone
              operator: In
              values: ["east"]
      - weight: 20
        preference:
          matchExpressions:
            - key: disk
              operator: In
              values: ["ssd"]
```{{copy}}

Only Linux nodes reach scoring. An east SSD node matches both preferences. The scores from this plugin are combined with other scheduler scores. A weight of 80 does not mean that 80% of replicas will land in east.

**Choose an operator**

Operator · Value rule  

In / NotIn · Supply one or more string values. NotIn can also match a missing key. Pair it with Exists if the key must be present.  

Exists / DoesNotExist · Omit values. These test whether the label key exists.  

Gt / Lt · Supply one integer string. These numerical operators apply to node selector requirements.  

**Verify the preference survived**

```bash
kubectl -n shop get deploy web -o yaml
kubectl get nodes -L kubernetes.io/os,topology.kubernetes.io/zone,disk
kubectl -n shop get pods -l app=web -o wide
```{{copy}}

IgnoredDuringExecution means a node label change alone does not cause the scheduler to move an already running Pod. Check newly scheduled replicas when testing a placement change.

</details>

Terminal help: `startexam help D4`

## D1 · Choose the right placement rule

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A team asks for four outcomes. Run only on SSD nodes, stay close to cache Pods, keep frontends on different hosts and distribute replicas evenly across zones. Which object does the scheduler inspect in each case?

**Question**

One Pod spec key for exact node labels, two affinity subkeys, then the spread key

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/D1.answer`

Select **Check** after solving. For details run `verifyexam D1`. Read the prompt again with `cat ~/D1.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A Deployment selector decides which Pods it owns. A nodeSelector chooses eligible nodes. A Pod affinity labelSelector finds other Pods. Mixing up those three selectors changes the problem.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the node label value directly. The hostname label may differ from the node object name. With a selector the scheduler still checks resources and taints. Confirm the replacement Pod’s NODE column.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **assigning pods to nodes**. Choose [Assigning Pods to Nodes](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/), then use Ctrl+F for `nodeSelector`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/D1.answer`

```plain
nodeSelector podAffinity podAntiAffinity topologySpreadConstraints
```{{copy}}

**Translate each sentence into a rule**

What the task says · Use this field in the incoming Pod spec  

Only SSD nodes · nodeSelector for equality. For sets, alternatives or comparisons, use required nodeAffinity.  

Prefer SSD nodes · preferredDuringSchedulingIgnoredDuringExecution under nodeAffinity. A different node can still win.  

Near a cache · podAffinity. Match labels on existing cache Pods. topologyKey decides whether near means the same host or the same zone.  

Separate frontends · podAntiAffinity. Select other frontend Pods. Use a required hostname rule if sharing a host is forbidden.  

Even across zones · topologySpreadConstraints. Count matching replicas per zone and constrain the size of the imbalance.  

Allow a tainted worker · A matching toleration lets the scheduler consider it. Add a hard placement rule if the Pod must go there.  

Wait for approval · schedulingGates delays scheduling before node selection starts.  

**Find the right YAML level**

```bash
kubectl explain pod.spec.nodeSelector
kubectl explain deployment.spec.template.spec.affinity
kubectl explain pod.spec.topologySpreadConstraints
kubectl get nodes -L disk,topology.kubernetes.io/zone
kubectl -n shop get pods -o wide --show-labels
```{{copy}}

For a standalone Pod the fields live under spec. For a Deployment, DaemonSet, StatefulSet or Job use spec.template.spec. A CronJob adds another level at spec.jobTemplate.spec.template.spec. Pod labels live under the template’s metadata.

A Deployment selector decides which Pods it owns. A nodeSelector chooses eligible nodes. A Pod affinity labelSelector finds other Pods. Mixing up those three selectors changes the problem.

**Match every required node label**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  nodeSelector:
    kubernetes.io/hostname: node01
```

</details>

Terminal help: `startexam help D1`

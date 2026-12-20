## D13 · Why replica three stays Pending

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Three lab nodes have distinct hostnames. Nodes one and two have disk=ssd. Node three is still labelled disk=hdd after a confirmed SSD upgrade. Three Pods use the rules below. Correct only a stale node label and preserve hard separation.

**Question**

Which node and label assignment correct the stale hardware inventory?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/D13.answer`

Select **Check** after solving. For details run `verifyexam D13`. Read the prompt again with `cat ~/D13.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

This exercise used the real scheduler with simulated Nodes. There were no kubelets. Assigned Pods still showed Pending. In a real cluster verify readiness separately. Never relabel an HDD as an SSD to hide a capacity shortage.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Count distinct eligible hostname values and inspect rules on already scheduled Pods. Required anti-affinity can reject an incoming Pod on behalf of a resident. Use FailedScheduling events to confirm that constraint.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **assigning pods to nodes**. Choose [Assigning Pods to Nodes](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/), then use Ctrl+F for `anti-affinity`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/D13.answer`

```plain
three disk=ssd
```{{copy}}

**inside each Pod spec**

```yaml
nodeSelector:
  disk: ssd
affinity:
  podAntiAffinity:
    requiredDuringSchedulingIgnoredDuringExecution:
      - labelSelector:
          matchLabels:
            app: red
        topologyKey: kubernetes.io/hostname
```{{copy}}

**Predict first, then read the event**

```bash
alias k=kubectl
k get nodes -L disk,kubernetes.io/hostname
k -n lab6 get pods -l app=red -o wide
k -n lab6 describe pod red-3
```{{copy}}

The first two Pods occupy the only eligible hostnames. The v1.37 scheduler reported one node that failed the node selector and two that failed Pod anti-affinity. Deleting the two running Pods cannot create a third eligible hostname.

**Repair the confirmed inventory error**

```bash
alias k=kubectl
k label node three disk=ssd --overwrite
k -n lab6 get pods -l app=red -o wide
k -n lab6 describe pod red-3
```{{copy}}

Observed assignment · Scheduler result  

red-1 and red-2 · The two bound to one and two. Either ordering would have met the requirement.  

red-3 before the fix · No assigned node. The scheduling event named two different constraints.  

red-3 after the fix · The scheduler assigned it to three. All three hostnames were distinct.  

This exercise used the real scheduler with simulated Nodes. There were no kubelets. Assigned Pods still showed Pending. In a real cluster verify readiness separately. Never relabel an HDD as an SSD to hide a capacity shortage.

</details>

Terminal help: `startexam help D13`

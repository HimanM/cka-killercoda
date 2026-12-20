## W17 · Admission, QoS and a missing replica

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A Deployment edit succeeds but the ReplicaSet reports FailedCreate. Determine whether quota, defaults or a security policy rejected its Pod. There is no application log yet.

**Question**

Which controller reports the rejection and what event reason should you inspect?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/W17.answer`

Select **Check** after solving. For details run `verifyexam W17`. Read the prompt again with `cat ~/W17.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Read k -n shop describe pod NAME after creation. An admission error, a Pending scheduling decision and a runtime crash require different evidence.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Trace Deployment to ReplicaSet events. FailedCreate indicates admission stopped creation before scheduling. Compare required fields and namespace usage with quota hard limits before changing node capacity.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **resource quotas**. Choose [Resource Quotas](https://kubernetes.io/docs/concepts/policy/resource-quotas/), then use Ctrl+F for `quota`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/W17.answer`

```plain
ReplicaSet FailedCreate
```{{copy}}

```bash
alias k=kubectl
k -n shop describe rs
k -n shop get resourcequota,limitrange -o yaml
k get namespace shop --show-labels
k -n shop get events --sort-by=.metadata.creationTimestamp
```{{copy}}

**01   Read the complete admission message**

Evidence · Decision  

Quota exceeded · Compare used, hard and the next Pod’s effective request. During a rollout include old Pods and surge. Adjust the authorized request or rollout plan.  

Minimum or ratio · Read the LimitRange. A default limit or request can change the object before quota evaluation. Explicit values still have to satisfy min, max and ratios.  

Restricted violation · Use a compatible non-root image and correct the Pod and container security contexts. Apply the same checks to init containers.  

**Pod and container fields inside a Pod spec**

```yaml
securityContext:
  runAsNonRoot: true
  seccompProfile:
    type: RuntimeDefault
containers:
  - name: app
    image: busybox:1.36
    command: ["sleep", "3600"]
    securityContext:
      runAsUser: 10001
      allowPrivilegeEscalation: false
      capabilities:
        drop:
          - ALL
```{{copy}}

**02   Check the admitted object**

For ordinary per-container resources, Guaranteed requires matching CPU and memory requests and limits on every container. BestEffort has none of those settings. Other cases are generally Burstable. Inspect status.qosClass on the actual Pod after defaults. Pod-level resource settings can also affect the result.

Read k -n shop describe pod NAME after creation. An admission error, a Pending scheduling decision and a runtime crash require different evidence.

</details>

Terminal help: `startexam help W17`

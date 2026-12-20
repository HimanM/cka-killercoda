## L2a · Scheduling filters and deliberate holds

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 03   /   Only w2 has disk=ssd. Its taint reads dedicated=batch:NoSchedule. A matching Deployment still cannot schedule.

**Question**

Give the matching taint string and exact toleration operator

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L2a.answer`

Select **Check** after solving. For details run `verifyexam L2a`. Read the prompt again with `cat ~/L2a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare key, value and effect with the taint on an otherwise eligible node. A toleration removes one exclusion but does not select the host or supply resources. Check the next scheduling event.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **taints tolerations**. Choose [Taints and Tolerations](https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/), then use Ctrl+F for `NoSchedule`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L2a.answer`

```plain
dedicated=batch:NoSchedule Equal
```{{copy}}

```bash
alias k=kubectl
k get nodes -L disk
k describe node w2
k -n shop edit deploy batch
```{{copy}}

Keep nodeSelector.disk set to ssd. Add a toleration under spec.template.spec with key dedicated, operator Equal, value batch and effect NoSchedule. Check the eventual node with k -n shop get pod -o wide. A toleration permits placement without selecting a host.

</details>

Terminal help: `startexam help L2a`

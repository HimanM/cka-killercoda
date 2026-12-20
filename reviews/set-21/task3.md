## L14a · Stale values after a rollout

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 21   /   A worker was terminated after its memory limit dropped. Decide whether the event was a container OOM or node eviction.

**Question**

Name the container termination reason for an OOM then the Pod-level eviction reason

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L14a.answer`

Select **Check** after solving. For details run `verifyexam L14a`. Read the prompt again with `cat ~/L14a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the previous termination reason and the configured limit. CPU requests influence placement, while a memory limit can cause termination. Check the replacement container under the same command and workload.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **resource management containers**. Choose [Resource Management for Pods and Containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/), then use Ctrl+F for `memory`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L14a.answer`

```plain
OOMKilled Evicted
```{{copy}}

```bash
alias k=kubectl
k -n shop describe pod worker-0
k -n shop logs worker-0 -c app --previous
k describe node w2
```{{copy}}

Check lastState.terminated.reason, current limits and node pressure. If the last termination was OOMKilled after the limit edit, restore the approved limit in the controller and watch the new Pod through load. Exit 137 alone is inconclusive.

</details>

Terminal help: `startexam help L14a`

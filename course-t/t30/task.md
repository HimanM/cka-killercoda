Both namespaces `ops-blue` and `ops-green` contain a Pod named `batch`, and one of them has no assigned node:
- Identify the unscheduled Pod and its `Warning` event reason.
- Save `<namespace> <pod> <reason>` as a single space-separated line in `~/warning.txt`.

Leave both `batch` Pods and all nodes unchanged.

Select **Check** when finished.

<details><summary>Tip</summary>

A Pending Pod might already have a node. Check placement before choosing between scheduler events and container startup events.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Match the namespace and object name first. An empty node assignment directs attention to the scheduler. Compare the reason on its Warning event with the separate Pod condition.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl events**. Choose [kubectl events](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_events/), then use Ctrl+F for `--for`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Find the exact object**

```bash
kubectl get pods -A --field-selector metadata.name=batch -o wide
kubectl events -A --types=Warning
kubectl -n ops-blue events --for pod/batch --types=Warning
kubectl -n ops-blue describe pod batch
```{{copy}}

The green Pod has a node. The blue Pod has no node and its PodScheduled condition is False. In its Warning row, read the reason column separately from the message. The node selector requests a label value that no eligible node has. Preemption cannot change node labels.

**02   Distinguish the event from the Pod condition**

```bash
kubectl get nodes -L lab.example/queue
kubectl -n ops-blue get events --sort-by=.metadata.creationTimestamp
echo 'ops-blue batch FailedScheduling' > ~/warning.txt
cat ~/warning.txt
```{{copy}}

FailedScheduling is the event reason. Unschedulable is the condition reason, and Pending is the phase. Repeated events can be aggregated. Sorting by creation time shows when an event object first appeared, so check the last occurrence in its details before reconstructing a timeline.

**Identify the event object and reason**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
type: Warning
reason: FailedScheduling
involvedObject:
  kind: Pod
  namespace: ops-blue
  name: batch
```

</details>

Terminal help: startexam help T30

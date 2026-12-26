**Written checkpoint.** No cluster resources are provisioned.

Pod `checkout` in namespace `shop` has `2` containers.
- Save the logs from the previous terminated instance of container `app` to `/tmp/previous.log`.
- Identify the highest-CPU Pod in namespace `shop` and determine whether a memory limit caused the restart.

### Question

Log flag for a prior instance, then sort flag for busiest Pod

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/T10.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Identify the restarting container from its status. Read the previous instance quickly, then compare its last termination reason and exit code. Capture only the requested stream in the answer file.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl logs**. Choose [kubectl logs](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_logs/), then use Ctrl+F for `previous`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T10.answer`

```plain
--previous --sort-by=cpu
```{{copy}}

**Keep evidence from the right container**

```bash
kubectl -n shop logs checkout -c app --previous > /tmp/previous.log
tail /tmp/previous.log
kubectl -n shop describe pod checkout
k -n shop get pod checkout -o yaml | grep -A8 lastState
```{{copy}}

The restart count belongs to a container. The previous log may disappear after replacement of the entire Pod. If the process never started, events usually explain more than logs. Capture the requested file before forcing another restart.

**Distinguish present usage from admission and history**

```bash
kubectl top nodes
kubectl -n shop top pod --sort-by=cpu
kubectl -n shop top pod checkout --containers
kubectl get apiservice v1beta1.metrics.k8s.io
kubectl -n shop get pod checkout -o yaml
```{{copy}}

Suppose the first data row is search at 310m CPU. That answers the current usage question. An app lastState of OOMKilled with a 128Mi limit warrants comparing the peak working set with that limit and node pressure. Current top output cannot reconstruct a past spike. Exit code 137 by itself only indicates a kill.

**Worked fix**

The measured normal working set is 180Mi and the lab specifies a 256Mi ceiling. Change the owning controller, preserve the sidecar and check replacement Pods for further restarts.

```bash
kubectl -n shop set resources deploy/checkout -c app --limits=memory=256Mi
kubectl -n shop rollout status deploy/checkout
```{{copy}}

If top reports an unavailable metrics API, inspect the APIService conditions and metrics-server logs. Scheduling uses requests even when live metrics are missing.

</details>

Terminal help: startexam help T10

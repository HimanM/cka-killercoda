## L12a · Unknown targets and an idle queue

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 18   /   The HPA target is unknown even though top shows CPU use. A sidecar was added in the latest deployment.

**Question**

Give the sidecar resources subfield required for utilization, in dot notation from requests

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L12a.answer`

Select **Check** after solving. For details run `verifyexam L12a`. Read the prompt again with `cat ~/L12a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the scale target and resource requests with the metric. CPU utilization requires a request denominator. A valid HPA manifest can still show unknown metrics when requests or the metrics service are absent.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **horizontal pod autoscaling**. Choose [Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/), then use Ctrl+F for `utilization`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L12a.answer`

```plain
requests.cpu
```{{copy}}

```bash
alias k=kubectl
k -n shop describe hpa web
k -n shop top pod --containers
k -n shop get deploy web -o yaml
```{{copy}}

A resource utilization metric needs CPU requests on all relevant containers. Set the missing sidecar request in the template. Wait for replacement Pods and fresh samples. Check ScalingActive and a numeric target. If only the application should count, inspect the ContainerResource metric option.

</details>

Terminal help: `startexam help L12a`

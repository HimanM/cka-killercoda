## L12a · Unknown targets and an idle queue

Repair 18   /   The HPA target is unknown even though top shows CPU use. A sidecar was added in the latest deployment.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the sidecar resources subfield required for utilization, in dot notation from requests

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L12a.answer`

Select **Check** after solving. For details run `verifyexam L12a`. Read the prompt again with `cat ~/L12a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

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

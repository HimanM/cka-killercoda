## W16 · Calculate two different replica budgets

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A request says “reserve 10% of what remains after other workloads.” The node already runs replicas of the Deployment being resized. Decide which requests to subtract and how much the application container can receive.

Use 3900m and 7600Mi allocatable. Existing requests of 2400m and 4000Mi already include 900m and 1200Mi of this app.

**Question**

3900m and 7600Mi total. Other apps request 1500m and 2800Mi. Three replicas each need a 20m and 40Mi sidecar. Give main-container budgets with units

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/W16.answer`

Select **Check** after solving. For details run `verifyexam W16`. Read the prompt again with `cat ~/W16.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

If asked for a reserve based on allocatable, use W4’s order of operations. The denominator changes the answer.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare total requests with allocatable capacity after reservations and existing workloads. The scheduler uses requested resources even when current usage is low. Multiply the per-replica figure before deciding the workload fits.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **resource management containers**. Choose [Resource Management for Pods and Containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/), then use Ctrl+F for `requests`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/W16.answer`

```plain
700m 1400Mi
```{{copy}}

**01   Separate the inputs**

```bash
alias k=kubectl
k describe node w2
k get pods -A --field-selector spec.nodeName=w2 -o wide
k -n shop get deploy web -o yaml
k -n shop top pods --containers
```{{copy}}

The first command shows schedulable capacity and reservations. Use placement and the existing template to identify which requests belong to web. The last command measures activity and is useful for load diagnosis.

Step · CPU and memory  

Allocatable · 3900m and 7600Mi.  

All existing requests · 2400m and 4000Mi. These include web’s 900m and 1200Mi.  

Other workloads · Subtract the current web requests. Other Pods reserve 1500m and 2800Mi.  

Remaining capacity · 3900 − 1500 = 2400m. 7600 − 2800 = 4800Mi.  

Keep ten percent free · Multiply each remainder by 0.9. The budget is 2160m and 4320Mi.  

Three replicas · Each Pod gets 720m and 1440Mi. If its reader needs 20m and 40Mi, the application gets 700m and 1400Mi.  

**02   Apply only the requested fields**

```bash
alias k=kubectl
k -n shop set resources deploy/web -c app --requests=cpu=700m,memory=1400Mi
k -n shop rollout status deploy/web --timeout=90s
k -n shop get pods -o wide
```{{copy}}

**03   A second node without existing web replicas**

8000m minus 5500m leaves 2500m. 8192Mi minus 6144Mi leaves 2048Mi. With no additional reserve, divide by three and round down to 833m and 682Mi per Pod. Check existing limits, init requests, overhead and surge separately.

If asked for a reserve based on allocatable, use W4’s order of operations. The denominator changes the answer.

**Compare requests and limits in the same container**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
resources:
  requests:
    cpu: 200m
    memory: 64Mi
  limits:
    memory: 256Mi
```

</details>

Terminal help: `startexam help W16`

**Written checkpoint.** No cluster resources are provisioned.

Three identical Pods must share one node with `4000m` allocatable CPU and `8192Mi` allocatable memory:
- Leave `10%` of allocatable CPU and memory free.
- Other workloads on the node already request `600m` CPU and `1024Mi` memory.
- Each new Pod includes a sidecar container requesting `50m` CPU and `64Mi` memory.
Calculate the maximum whole-unit CPU and memory request per main container.

### Question

Allocatable is 4000m and 8192Mi. Give the CPU and memory per main container including units

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/W4.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

If the task says 10% of remaining capacity, subtract existing requests first. That changes the answer. CPU m means millicores. Memory Mi means mebibytes. Live top output is a different measurement.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare total requests with allocatable capacity after reservations and existing workloads. The scheduler uses requested resources even when current usage is low. Multiply the per-replica figure before deciding the workload fits.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **resource management containers**. Choose [Resource Management for Pods and Containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/), then use Ctrl+F for `requests`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/W4.answer`

```plain
950m 2052Mi
```{{copy}}

**Read the denominator**

```bash
kubectl describe node node01
kubectl get node node01 \
  -o jsonpath='{.status.allocatable.cpu}{" "}{.status.allocatable.memory}'
kubectl get pods -A --field-selector spec.nodeName=node01
```{{copy}}

In this exercise allocatable is 4000m and 8192Mi. Existing totals exclude the workload being resized. Assume no additional Pod overhead or larger init requirement. Use allocated requests from describe and check whether old replicas are already in those numbers.

Step · CPU and memory  

Reserve 10% · 400m and 819.2Mi. Round the memory reserve up to 820Mi to keep the promise.  

Remove other requests · 4000 - 400 - 600 = 3000m. Memory is 8192 - 820 - 1024 = 6348Mi.  

Divide by three · Each whole Pod can request 1000m and 2116Mi.  

Deduct the sidecar · Each main container can request 950m and 2052Mi.  

Check the total · 3 × 1000 + 600 = 3600m. Memory is 3 × 2116 + 1024 = 7372Mi. Both meet the reserve.  

**Patch the intended container**

```bash
kubectl -n shop set resources deploy/worker -c main \
  --requests=cpu=950m,memory=2052Mi
kubectl -n shop get pods -l app=worker -o wide
kubectl -n shop describe deploy worker
```{{copy}}

Check limits, quota, init containers and rollout surge before using the theoretical maximum. A fourth Pod may have nowhere to run during an update.

If the task says 10% of remaining capacity, subtract existing requests first. That changes the answer. CPU m means millicores. Memory Mi means mebibytes. Live top output is a different measurement.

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

Terminal help: startexam help W4

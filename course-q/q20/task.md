## q20 · Release handoff

Save an autoscaling/v2 HPA for Deployment beacon as /tmp/beacon-hpa.yaml. Name it beacon in release-lab. Use 2 to 7 replicas, CPU utilization 65% and scale-down stabilization 120 seconds. Validate without installing. Explain the missing CPU request.

Work from ~/cka-mock/release. Use the starter chart there. Use a fresh lab for a new attempt.

`cd ~/cka-mock/release`

Select **Check** after solving. For details run `verifyexam q20`. Read the prompt again with `cat ~/q20.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with verifyexam cka-mock 4. See K17 for the answer key and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the scale target and resource requests with the metric. CPU utilization requires a request denominator. A valid HPA manifest can still show unknown metrics when requests or the metrics service are absent.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **horizontal pod autoscaling**. Choose [Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/), then use Ctrl+F for `utilization`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

05   Generate, edit and stop

```bash
alias k=kubectl
k -n release-lab autoscale deploy beacon --min=2 --max=7 --cpu=65% \
  --dry-run=client -o yaml > /tmp/beacon-hpa.yaml
vi /tmp/beacon-hpa.yaml
```{{copy}}

Remove generated status. Insert the following under spec alongside metrics and scaleTargetRef. Keep the target name beacon.

**inside spec**

```yaml
  behavior:
    scaleDown:
      stabilizationWindowSeconds: 120
```{{copy}}

```bash
alias k=kubectl
k apply --dry-run=server -f /tmp/beacon-hpa.yaml
k -n release-lab get hpa
k -n release-lab get deploy beacon -o yaml
```{{copy}}

The tested draft passed server validation. The namespace still contained no HPA. P13’s chart lacks a CPU request. A working utilization-based policy needs appropriate CPU requests on the relevant containers and working metrics.

> **Tip** For D4 score the rendered output and unchanged base. For D5 score the validated file and proof that it remains unapplied. Full marks across K15-K16 are ten. Do not install the overlay or modify the chart to earn extra points.

</details>

Terminal help: `startexam help q20`

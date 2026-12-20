## W14 · Patch the generated HPA locally

Generate a new shop/web autoscaler, use two metrics and set a 300-second scale-down window without opening an editor. CPU should average 250m per Pod and memory utilization should average 70%.

Use 2 to 8 replicas. Save ~/final.yaml. Do not install the HPA.

Select **Check** after solving. For details run `verifyexam W14`. Read the prompt again with `cat ~/W14.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

For a percentage, always include %. The v1.37 command --cpu=60 selects a quantity. For an existing policy avoid a merge patch to the metrics list unless you intend to replace the list.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the existing metrics array before changing scale behavior. Keep every metric and change the requested window only. Validate the autoscaling/v2 render and inspect its target.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **horizontal pod autoscaling**. Choose [Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/), then use Ctrl+F for `behavior`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Start with a quantity and a percentage**

```bash
alias k=kubectl
k -n shop autoscale deploy web --min=2 --max=8 \
  --cpu=250m --memory=70% --dry-run=client -o yaml > draft.yaml
k patch --local -f draft.yaml --type=merge \
  -p '{"spec":{"behavior":{"scaleDown":{"stabilizationWindowSeconds":300}}}}' \
  -o yaml > final.yaml
k apply --dry-run=server -f final.yaml
grep -E 'average|stabilization|type:|name:' final.yaml
```{{copy}}

Expect AverageValue with 250m for CPU and Utilization with 70 for memory. Confirm the memory requests. Use k apply -f final.yaml only when instructed to install it. For checked-in manifests, remove generated status fields.

**Second case  /  which metric wins?**

At four replicas, average CPU is 125m and memory is 105% of requests. CPU recommends two replicas. Memory recommends six. The larger recommendation is six, subject to the allowed range and scaling policies. A failed metric can block a downscale even if another metric suggests reducing replicas.

**Third case  /  zero replicas**

A CPU-only HPA cannot wake a Pod that does not exist. Kubernetes 1.37 supports a zero minimum when HPAScaleToZero is enabled on the API server and controller manager and at least one Object or External metric is supplied. Confirm the metric adapter can report it while no Pods exist.

```bash
alias k=kubectl
k explain hpa.spec.minReplicas --api-version=autoscaling/v2
k get apiservices | grep -E 'external.metrics|custom.metrics'
```{{copy}}

For a percentage, always include %. The v1.37 command --cpu=60 selects a quantity. For an existing policy avoid a merge patch to the metrics list unless you intend to replace the list.

**Read the CPU target as a percentage of requests**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 60
```

</details>

Terminal help: `startexam help W14`

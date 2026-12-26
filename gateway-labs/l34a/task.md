Save the served `gateway.networking.k8s.io` API resource names (one per line) to `~/resources`, and save the `controllerName` of GatewayClass `cka-eg` to `~/controller` without modifying the cluster.

Envoy Gateway is installed. Check `~/gateway.txt` for reference details and leave all cluster objects unchanged.

Select **Check** when finished.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Separate API discovery from controller ownership. Match controllerName to the running implementation, then inspect the class Accepted condition. A stored class alone cannot program a data plane.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `GatewayClass`. Check the installed version with kubectl explain.

[GatewayClass](https://gateway-api.sigs.k8s.io/reference/api-types/gatewayclass/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl api-resources --api-group=gateway.networking.k8s.io -o name > ~/resources
kubectl get gatewayclass cka-eg -o jsonpath='{.spec.controllerName}' > ~/controller
```{{copy}}

**Check controller ownership and observed generation**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
status:
  conditions:
    - type: Accepted
      status: "True"
      observedGeneration: 3
```

</details>

Terminal help: startexam help L34a

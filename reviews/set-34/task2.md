## N17 · Install a Gateway controller in a lab

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A fresh practice cluster has no Gateway API resources or controller. The exercise explicitly selects Envoy Gateway. Build a class named cka-eg and verify the controller takes ownership.

**Question**

Full controllerName for the default Envoy Gateway controller

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N17.answer`

Select **Check** after solving. For details run `verifyexam N17`. Read the prompt again with `cat ~/N17.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A CRD makes the object storable. A controller reconciles it. A data plane carries the request. Check all three, then confirm the route with the intended host, path and protocol.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Separate API discovery from controller ownership. Match controllerName to the running implementation, then inspect the class Accepted condition. A stored class alone cannot program a data plane.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `GatewayClass`. Check the installed version with kubectl explain.

[GatewayClass](https://gateway-api.sigs.k8s.io/reference/api-types/gatewayclass/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/N17.answer`

```plain
gateway.envoyproxy.io/gatewayclass-controller
```{{copy}}

**Check who owns the APIs**

```bash
alias k=kubectl
k get crd | grep gateway.networking.k8s.io
k get deploy -A | grep -i gateway
helm list -A
```{{copy}}

The example follows the Envoy Gateway quickstart at v1.10.1. Check the version compatibility matrix first. If a provider owns the CRDs, follow its installation path. In an existing exam environment reuse the supplied class unless asked to install infrastructure.

**Install the pinned chart only on the fresh lab**

```bash
helm show chart oci://docker.io/envoyproxy/gateway-helm --version v1.10.1
helm install eg oci://docker.io/envoyproxy/gateway-helm --version v1.10.1 \
  -n envoy-gateway-system --create-namespace
k -n envoy-gateway-system wait --timeout=5m \
  --for=condition=Available deploy/envoy-gateway
k api-resources --api-group=gateway.networking.k8s.io
```{{copy}}

**cka-eg.yaml**

```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: GatewayClass
metadata:
  name: cka-eg
spec:
  controllerName: gateway.envoyproxy.io/gatewayclass-controller
```{{copy}}

```bash
alias k=kubectl
k apply -f cka-eg.yaml
k wait --for=condition=Accepted gatewayclass/cka-eg --timeout=90s
k get gatewayclass cka-eg -o yaml
```{{copy}}

A GatewayClass is cluster-scoped. Use cka-eg as gatewayClassName in N8 for this lab. Check Gateway Programmed and the route’s parent status independently. A local cluster may lack a load-balancer implementation.

A CRD makes the object storable. A controller reconciles it. A data plane carries the request. Check all three, then confirm the route with the intended host, path and protocol.

</details>

Terminal help: `startexam help N17`

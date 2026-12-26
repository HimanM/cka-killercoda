**Written checkpoint.** No cluster resources are provisioned.

Gateway `public` in namespace `shop` has listener `grpc`. Route only gRPC method `inventory.Stock/Reserve` for host `rpc.lab` to Service `stock` on port `50051`, leaving other methods unmatched. Identify the Gateway API route kind and the service and method fields.

### Question

Route kind and exact fully qualified service and method as two separate words after the kind

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/N16.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

The service field in a method match names the protobuf service. The backend name selects a Kubernetes Service. Discover both independently.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Match the parent protocol and the exact gRPC service and method. Check the backend Service port and application protocol. Test with a gRPC client because a plain HTTP status cannot validate the method.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `GRPCRoute`. Check the installed version with kubectl explain.

[GRPCRoute](https://gateway-api.sigs.k8s.io/reference/api-types/grpcroute/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/N16.answer`

```plain
GRPCRoute inventory.Stock Reserve
```{{copy}}

**Verify the API and implementation**

```bash
alias k=kubectl
k api-resources --api-group=gateway.networking.k8s.io
k -n shop describe gateway public
k -n shop get svc stock -o yaml
```{{copy}}

Check supportedKinds, namespace permissions and implementation support for HTTP/2. For a plaintext HTTP/2 backend the controller may use Service port appProtocol kubernetes.io/h2c. Confirm the backend protocol before changing it.

**stock.yaml**

```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: GRPCRoute
metadata:
  name: reserve
  namespace: shop
spec:
  parentRefs:
    - name: public
      sectionName: grpc
  hostnames:
    - rpc.lab
  rules:
    - matches:
        - method:
            type: Exact
            service: inventory.Stock
            method: Reserve
      backendRefs:
        - name: stock
          port: 50051
```{{copy}}

```bash
alias k=kubectl
k apply --dry-run=server -f stock.yaml && k apply -f stock.yaml
k -n shop get grpcroute reserve -o yaml
```{{copy}}

Read the current parent’s Accepted and ResolvedRefs conditions. Use the supplied test client and an approved test payload to compare Reserve with a method outside this rule. A gRPC status code and the selected backend give stronger evidence than HTTP 200.

The service field in a method match names the protobuf service. The backend name selects a Kubernetes Service. Discover both independently.

</details>

Terminal help: startexam help N16

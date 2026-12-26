**N16 · Route one gRPC method**

**Written checkpoint.** No cluster resources are provisioned.

Gateway `public` in namespace `shop` has listener `grpc`. Route only gRPC method `inventory.Stock/Reserve` for host `rpc.lab` to Service `stock` on port `50051`, leaving other methods unmatched. Identify the Gateway API route kind and the service and method fields.

### Question

Route kind and exact fully qualified service and method as two separate words after the kind

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/N16.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

## N23 · Give an external database a Service name

Expose an existing database through a stable cluster name. No Pod in the cluster owns it. For this example 192.0.2.40 represents a reachable external address. Replace it with the assigned server.

Create selectorless legacy-db on port 5432 with port name db and EndpointSlice legacy-db-1. Keep the sample address.

Select **Check** after solving. For details run `verifyexam N23`. Read the prompt again with `cat ~/N23.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use a client image with a compatible nc. A selectorless external endpoint cannot be tested by API-server port forwarding to the Service. Test from the intended network.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Decide whether the consumer needs a DNS alias or a virtual IP backed by explicit endpoints. Inspect the returned record type. An alias does not proxy traffic or rewrite an HTTP Host header.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **virtual IPs service proxies**. Choose [Service](https://kubernetes.io/docs/concepts/services-networking/service/), then use Ctrl+F for `ExternalName`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**external-db.yaml**

```yaml
apiVersion: v1
kind: Service
metadata:
  name: legacy-db
  namespace: shop
spec:
  ports:
    - name: db
      port: 5432
      protocol: TCP
---
apiVersion: discovery.k8s.io/v1
kind: EndpointSlice
metadata:
  name: legacy-db-1
  namespace: shop
  labels:
    kubernetes.io/service-name: legacy-db
    endpointslice.kubernetes.io/managed-by: lab.example.com
addressType: IPv4
ports:
  - name: db
    protocol: TCP
    port: 5432
endpoints:
  - addresses:
      - "192.0.2.40"
    conditions:
      ready: true
```{{copy}}

**How the association works**

The Service intentionally omits selector. The slice belongs to the same namespace. Its service-name label identifies the Service. The named port links the two port lists. The slice owner must maintain the address and readiness. Never substitute another Service’s ClusterIP.

```bash
alias k=kubectl
k apply --dry-run=server -f external-db.yaml
k apply -f external-db.yaml
k -n shop get endpointslice -l kubernetes.io/service-name=legacy-db
k -n shop exec client -- nc -vz legacy-db 5432
```{{copy}}

Use a client image with a compatible nc. A selectorless external endpoint cannot be tested by API-server port forwarding to the Service. Test from the intended network.

</details>

Terminal help: `startexam help N23`

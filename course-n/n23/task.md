## N23 · Give an external database a Service name

### In shop, expose an external database at 192.0.2.40 through selectorless Service legacy-db. Use TCP 5432 with port name db.

Name the EndpointSlice legacy-db-1, mark the endpoint ready and use lab.example.com as its manager. The address is for configuration only.

Select **Check** or run `verifyexam N23`.

<details><summary>Tip</summary>

Compare the port names and Service ownership label on the EndpointSlice. Inspect the stored address and readiness condition.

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
k -n shop get endpointslice legacy-db-1 -o yaml
```{{copy}}

No database is listening at the documentation address. A selectorless external endpoint cannot be tested by API-server port forwarding to the Service. Test from the intended network.

</details>

Terminal help: `startexam help N23`

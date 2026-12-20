## N24 · Select the right exposure mechanism

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Choose between name indirection, endpoint discovery and externally managed traffic. These three independent examples assume the shop namespace. Select just the resource the task calls for.

**Question**

Service type for a DNS alias, clusterIP value for direct endpoint discovery, then managed external Service type

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N24.answer`

Select **Check** after solving. For details run `verifyexam N24`. Read the prompt again with `cat ~/N24.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

sessionAffinity ClientIP can keep the same client on one endpoint. Check that field before inferring a broken load distribution from repeated requests.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Start from where the caller runs. A pending external address can reflect absent load-balancer infrastructure while the Service already has endpoints. Test the supported path and report which address was actually reached.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **virtual IPs service proxies**. Choose [Service](https://kubernetes.io/docs/concepts/services-networking/service/), then use Ctrl+F for `LoadBalancer`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/N24.answer`

```plain
ExternalName None LoadBalancer
```{{copy}}

**service-types.yaml**

```yaml
apiVersion: v1
kind: Service
metadata:
  name: vendor
  namespace: shop
spec:
  type: ExternalName
  externalName: api.vendor.example
---
apiVersion: v1
kind: Service
metadata:
  name: members
  namespace: shop
spec:
  clusterIP: None
  selector:
    app: ledger
  ports:
    - name: peer
      port: 7000
---
apiVersion: v1
kind: Service
metadata:
  name: public
  namespace: shop
spec:
  type: LoadBalancer
  selector:
    app: web
  ports:
    - port: 80
      targetPort: 8080
```{{copy}}

Test · Interpretation  

nslookup vendor · A CNAME leads to the configured DNS name. The provider still checks HTTP Host and certificate identity. No virtual IP proxy rewrites them.  

nslookup members · Headless DNS can return multiple endpoint IPs. Check readiness and the intended publishNotReadyAddresses setting for peer discovery.  

k -n shop describe svc public · Inspect allocation events and ingress addresses. A working ClusterIP does not supply a missing external load balancer.  

sessionAffinity ClientIP can keep the same client on one endpoint. Check that field before inferring a broken load distribution from repeated requests.

</details>

Terminal help: `startexam help N24`

## N27 · Build a DNS lab with two Service types

### In catalog, create Services books for a stable virtual IP and peers for direct endpoint discovery. Both select app=books. Compare their DNS records before any backend is present.

Expose port http on 80 targeting web. The lab supplies tools/probe. N28 is a separate session with a backend task.

Select **Check** or run `verifyexam N27`.

<details><summary>Tip</summary>

The Service port name http is the DNS SRV label. The targetPort name web must match the container port. They perform different jobs and need not be identical.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare a named Service port with the endpoint port. SRV includes a port and target whereas an address record supplies only an IP. A headless Service can publish individual backend names.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **DNS services pods**. Choose [DNS for Services and Pods](https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/), then use Ctrl+F for `SRV`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
alias k=kubectl
k -n tools wait pod/probe --for=condition=Ready --timeout=90s
vi names.yaml
```{{copy}}

**names.yaml**

```yaml
apiVersion: v1
kind: Service
metadata:
  name: books
  namespace: catalog
spec:
  selector:
    app: books
  ports:
    - name: http
      port: 80
      targetPort: web
---
apiVersion: v1
kind: Service
metadata:
  name: peers
  namespace: catalog
spec:
  clusterIP: None
  selector:
    app: books
  ports:
    - name: http
      port: 80
      targetPort: web
```{{copy}}

```bash
alias k=kubectl
k apply --dry-run=server -f names.yaml
k apply -f names.yaml
k -n catalog get svc,endpointslice
k -n tools exec probe -- nslookup books.catalog
k -n tools exec probe -- nslookup peers.catalog
```{{copy}}

Use the supplied BusyBox client in tools. Under the default CoreDNS Kubernetes plugin, books can have an address even with no backends. A headless peers has no virtual IP to publish. J30 explains the alternate behavior when the plugin hides empty Services.

The Service port name http is the DNS SRV label. The targetPort name web must match the container port. They perform different jobs and need not be identical.

</details>

Terminal help: `startexam help N27`

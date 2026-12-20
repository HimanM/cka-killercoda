## N27 · Build a DNS lab with two Service types

In a fresh catalog namespace, give one backend two names. Use books for a stable virtual IP and peers for direct endpoint discovery. Both should select app=books. Create the Services first so you can compare DNS before and after the Pod starts.

Expose both Services with named port http 80 targeting web. The server comes in N28.

Select **Check** after solving. For details run `verifyexam N27`. Read the prompt again with `cat ~/N27.txt`. Verify runtime behavior separately.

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
k create ns catalog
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

Use an existing BusyBox client in tools. Under the default CoreDNS Kubernetes plugin, books can have an address even with no backends. A headless peers has no virtual IP to publish. J30 explains the alternate behavior when the plugin hides empty Services.

The Service port name http is the DNS SRV label. The targetPort name web must match the container port. They perform different jobs and need not be identical.

</details>

Terminal help: `startexam help N27`

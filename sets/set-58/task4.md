## N28 · Give the endpoint an individual name

Continue N27. A client needs shelf.peers.catalog.svc.cluster.local to resolve to a Pod IP. The application should also be available via books.catalog. Keep the same backend and leave both Services unchanged.

Create Pod shelf with named port web on 80. Both Services and a BusyBox probe in catalog are supplied.

Select **Check** after solving. For details run `verifyexam N28`. Read the prompt again with `cat ~/N28.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

One Ready backend means peers and shelf.peers return the same Pod address. The books name should return its Service IP. If both names resolve but only the direct request works, check J7. A DNS answer alone proves no HTTP exchange.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Match serviceName or subdomain to a headless Service, then follow its selector to Ready Pod IPs. Resolve the individual hostname and compare its answer with the Pod address, since a Service-wide lookup can hide a missing record.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **StatefulSets**. Choose [StatefulSets](https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/), then use Ctrl+F for `stable network`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**shelf.yaml**

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: shelf
  namespace: catalog
  labels:
    app: books
spec:
  hostname: shelf
  subdomain: peers
  containers:
    - name: nginx
      image: nginx:1.27
      ports:
        - name: web
          containerPort: 80
```{{copy}}

**01   Check what the controller published**

```bash
alias k=kubectl
k apply -f shelf.yaml
k -n catalog wait pod/shelf --for=condition=Ready --timeout=90s
k -n catalog get pod shelf -o wide
k -n catalog get endpointslice -l kubernetes.io/service-name=peers -o yaml
```{{copy}}

The Pod label joins both Services. Its hostname and subdomain supply an individual DNS name under the matching headless Service. Check the hostname, address and ready condition in the slice. Use the actual cluster domain in the next queries.

**02   Compare the virtual IP, endpoint and application**

```bash
alias k=kubectl
k -n catalog exec probe -- nslookup books.catalog.svc.cluster.local.
k -n catalog exec probe -- nslookup peers.catalog.svc.cluster.local.
k -n catalog exec probe -- nslookup shelf.peers.catalog.svc.cluster.local.
k -n catalog exec probe -- wget -T 3 -O- http://books.catalog/
k -n catalog exec probe -- wget -T 3 -O- http://peers.catalog/
```{{copy}}

One Ready backend means peers and shelf.peers return the same Pod address. The books name should return its Service IP. If both names resolve but only the direct request works, check J7. A DNS answer alone proves no HTTP exchange.

</details>

Terminal help: `startexam help N28`

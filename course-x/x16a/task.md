## X16a · Expose a backend or alias another name

A   Publish shop/web through a provider-managed load balancer named web-lb, port 443 to a TLS listener on 8443. Keep the existing Service untouched and save a draft before applying.

Save ~/lb.yaml and create web-lb. External address allocation is outside this check.

Select **Check** after solving. For details run `verifyexam X16a`. Read the prompt again with `cat ~/X16a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Choose ClusterIP for an internal virtual address, NodePort for a node address and port, LoadBalancer for a provider frontend and ExternalName for a DNS alias. A headless Service can return backend addresses directly.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Start from where the caller runs. A pending external address can reflect absent load-balancer infrastructure while the Service already has endpoints. Test the supported path and report which address was actually reached.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **virtual IPs service proxies**. Choose [Service](https://kubernetes.io/docs/concepts/services-networking/service/), then use Ctrl+F for `LoadBalancer`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Answer A   Generate and review**

```bash
alias k=kubectl
k -n shop expose deploy web --name=web-lb --type=LoadBalancer \
  --port=443 --target-port=8443 --dry-run=client -o yaml > lb.yaml
k apply --dry-run=server -f lb.yaml
k apply -f lb.yaml
k -n shop describe svc web-lb
k -n shop get endpointslice -l kubernetes.io/service-name=web-lb
```{{copy}}

Check the external IP or hostname and provider events. Confirm backend TLS and the certificate name with the intended client. Port 443 alone does not create a TLS terminator.

**Follow the Service port to the target port**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  selector:
    app: api
  ports:
    - name: http
      port: 80
      targetPort: 8080
```

</details>

Terminal help: `startexam help X16a`

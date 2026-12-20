## X16b · Expose a backend or alias another name

B   In tools, make the DNS name catalog point to catalog.shop.svc.cluster.local. Do not create a selector or a second virtual IP.

Create the alias in tools.

Select **Check** after solving. For details run `verifyexam X16b`. Read the prompt again with `cat ~/X16b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Choose ClusterIP for an internal virtual address, NodePort for a node address and port, LoadBalancer for a provider frontend and ExternalName for a DNS alias. A headless Service can return backend addresses directly.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Decide whether the consumer needs a DNS alias or a virtual IP backed by explicit endpoints. Inspect the returned record type. An alias does not proxy traffic or rewrite an HTTP Host header.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **virtual IPs service proxies**. Choose [Service](https://kubernetes.io/docs/concepts/services-networking/service/), then use Ctrl+F for `ExternalName`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Answer B   Create a DNS alias**

```bash
alias k=kubectl
k -n tools create service externalname catalog \
  --external-name=catalog.shop.svc.cluster.local
k -n tools patch svc catalog --type=merge -p '{"spec":{"selector":null}}'
k -n tools get svc catalog -o yaml
k -n tools exec probe -- nslookup catalog
```{{copy}}

The generator can add an app selector. Remove it to meet the task. Check the CNAME and target address. An ExternalName does not proxy traffic or rewrite the Host header. HTTPS can fail on a certificate name mismatch.

Choose ClusterIP for an internal virtual address, NodePort for a node address and port, LoadBalancer for a provider frontend and ExternalName for a DNS alias. A headless Service can return backend addresses directly.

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

Terminal help: `startexam help X16b`

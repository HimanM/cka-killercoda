Service `catalog` in namespace `shop` targets named port `http`, while Pod `catalog` declares only port name `web` on `8080`. Repair the existing Service `catalog` to use named `targetPort` `web` and preserve port `80`.

Keep a named `targetPort` on Service `catalog` in namespace `shop` and test from Pod `probe` in namespace `tools`.

Select **Check** when finished.

<details><summary>Tip</summary>

Compare the Service target with the actual container port.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Trace Service port to targetPort and then to the actual socket. A named target must match the container port name. Check the resolved port in the EndpointSlice before retrying from a client.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **virtual IPs service proxies**. Choose [Service](https://kubernetes.io/docs/concepts/services-networking/service/), then use Ctrl+F for `targetPort`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n shop get pod catalog --show-labels
kubectl -n shop get svc catalog -o yaml
kubectl -n shop patch svc catalog --type=merge -p '{"spec":{"ports":[{"port":80,"targetPort":"web"}]}}'
kubectl -n shop get endpointslice
kubectl -n tools exec probe -- wget -T 3 -O- http://catalog.shop/
```{{copy}}

Alternatively, use kubectl -n shop edit svc catalog and set spec.ports[0].targetPort to web. Keep port 80. The endpoint can appear before the Service starts forwarding. Retry the last request from the same client until it returns ok.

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

Terminal help: startexam help L27b

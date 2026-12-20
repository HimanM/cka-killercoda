## L4b · First fix selection, then the socket

Repair 07   /   Slice addresses now exist. Requests to Service port 80 fail while a direct connection to Pod port 8080 succeeds.

Repair the existing Service catalog in shop. Preserve port 80. Test from tools/probe.

Select **Check** after solving. For details run `verifyexam L4b`. Read the prompt again with `cat ~/L4b.txt`. Verify runtime behavior separately.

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
kubectl -n shop patch svc catalog --type=merge -p '{"spec":{"ports":[{"port":80,"targetPort":8080}]}}'
kubectl -n shop get endpointslice
kubectl -n tools exec probe -- wget -T 3 -O- http://catalog.shop/
```{{copy}}

Alternatively, use kubectl -n shop edit svc catalog and set spec.ports[0].targetPort to 8080. Keep port 80. The endpoint can appear before the Service starts forwarding. Retry the last request from the same client until it returns ok.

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

Terminal help: `startexam help L4b`

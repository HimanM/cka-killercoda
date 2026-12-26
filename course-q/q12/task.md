**Namespace:** `pathlab`

In namespace `pathlab`, keep Service `entry` on TCP port `80` and set its numeric `targetPort` to `80`. Verify the endpoint port and inspect backend readiness.

Keep both client Pods and NetworkPolicy `isolate` in namespace `pathlab`. DNS checks assume standard `kube-dns` labels and a policy-capable cluster.

Select **Check** when finished.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with `verifyexam cka-mock 3` and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Trace Service port to targetPort and then to the actual socket. A named target must match the container port name. Check the resolved port in the EndpointSlice before retrying from a client.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **virtual IPs service proxies**. Choose [Service](https://kubernetes.io/docs/concepts/services-networking/service/), then use Ctrl+F for `targetPort`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Retain the Service IP and frontend port

```bash
alias k=kubectl
k -n pathlab patch svc entry --type=json \
  -p '[{"op":"replace","path":"/spec/ports/0/targetPort","value":80}]'
k -n pathlab get endpointslices -l kubernetes.io/service-name=entry -o yaml
k -n pathlab exec outsider -- wget -T 3 -O- http://entry/
```{{copy}}

Before adding the ingress NetworkPolicy, `outsider` should receive the nginx page. The probe may still fail because isolate selects its egress. Keep this baseline so the later negative test has meaning.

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

Terminal help: startexam help q12

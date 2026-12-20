## G3 · Test the proxy without a public IP

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The class is accepted and both resources exist, yet the load balancer has no address. Prove local routing and record exactly what is still unresolved.

**Question**

Which kubectl operation can reach a proxy Service through the API? Give the verb only

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/G3.answer`

Select **Check** after solving. For details run `verifyexam G3`. Read the prompt again with `cat ~/G3.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Press Ctrl+C in terminal one when done. A tunnel to web instead of the proxy would bypass every route you are trying to test.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Locate the proxy Service belonging to the intended Gateway. Port-forward that Service and supply the expected Host header. A working local request proves the proxy path while external address provisioning remains separate.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Request flow`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/G3.answer`

```plain
port-forward
```{{copy}}

**01   Find the generated frontend**

```bash
alias k=kubectl
k -n cka-gw get gateway edge -o yaml
k get svc -A -l gateway.envoyproxy.io/owning-gateway-name=edge \
  --show-labels
k -n envoy-gateway-system get deploy,pods,svc -o wide
```{{copy}}

Envoy’s generated names can change. Match the owning Gateway’s name and namespace on the proxy Service. Read its ports. The controller receives configuration updates. The separate proxy receives application traffic.

**02   Use two terminals on the same lab host**

In terminal one, substitute the discovered Service for PROXY and its actual namespace. Leave the forward running. The default bind is local.

```bash
alias k=kubectl
k -n envoy-gateway-system port-forward svc/PROXY 8888:80
```{{copy}}

In terminal two, use the listener host rather than the numeric destination as the HTTP host.

```bash
curl -i -H 'Host: app.example.com' http://127.0.0.1:8888/
k -n cka-gw logs deploy/web --tail=4
```{{copy}}

**03   Interpret the evidence**

Observation · Next step  

No selected Pod · Inspect the proxy Deployment and Service selector. A Service without a live selected Pod cannot support this tunnel.  

Request reaches web · The controller has programmed at least the tested route. The external load balancer and network are still untested.  

404 or 503 · Compare proxy and backend logs. Check route matches, resolved references and healthy addresses before changing the listener.  

Press Ctrl+C in terminal one when done. A tunnel to web instead of the proxy would bypass every route you are trying to test.

**Follow the parent listener and backend Service port**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  parentRefs:
    - name: edge
      sectionName: http
  rules:
    - backendRefs:
        - name: api
          port: 80
```

</details>

Terminal help: `startexam help G3`
